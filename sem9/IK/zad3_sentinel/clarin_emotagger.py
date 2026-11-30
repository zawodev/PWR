#!/usr/bin/env python3
"""Uruchamia CLARIN-PL Emotagger na tekstach z data/ i dokleja wyniki do partial_results.csv.

Uzycie:
    .venv/bin/python clarin_emotagger.py              # pelny przebieg (3 pomiary na tekst)
    .venv/bin/python clarin_emotagger.py --limit 2    # szybki test na 2 tekstach
    .venv/bin/python clarin_emotagger.py --runs 1

Wyniki:
    results_with_clarin.csv   - kopia partial_results.csv + kolumny clarin_* po prawej
    clarin_timings.csv        - czasy kazdego przebiegu osobno
    clarin_meta.json          - parametry sprzetu/srodowiska (do kryterium 9 w raporcie)
    clarin_raw/               - surowe odpowiedzi API (cache - ponowne uruchomienie ich nie odpytuje)

Czas jest mierzony end-to-end po stronie klienta (time.perf_counter): obejmuje
podroz przez siec, kolejke i przetwarzanie na serwerze CLARIN. Logowanie (Connection)
odbywa sie raz, przed pomiarami, i nie jest wliczane. CLARIN limituje liczbe zapytan
(HTTP 429, Retry-After ~30 s) - skrypt wtedy czeka i ponawia, a czas oczekiwania NIE
jest wliczany do pomiaru (liczy sie tylko udany request).
"""
import argparse
import csv
import glob
import json
import os
import platform
import statistics
import sys
import time
from datetime import datetime, timezone

import requests
from dotenv import load_dotenv
from lpmn_client_biz import Connection

HERE = os.path.dirname(os.path.abspath(__file__))
INPUT_CSV = os.path.join(HERE, "partial_results.csv")
OUTPUT_CSV = os.path.join(HERE, "results_with_clarin.csv")
TIMINGS_CSV = os.path.join(HERE, "clarin_timings.csv")
META_JSON = os.path.join(HERE, "clarin_meta.json")
RAW_DIR = os.path.join(HERE, "clarin_raw")
DATA_GLOB = os.path.join(HERE, "data", "*", "*.txt")

LPMN = ["emotagger"]  # mode domyslny = "text" (caly tekst, teksty sa < 200 slow)
EMOTIONS = ["joy", "trust", "anticipation", "surprise", "fear", "sadness", "disgust", "anger"]
SENTIMENTS = ["positive", "negative", "neutral"]
LABELS = EMOTIONS + SENTIMENTS
EMOTION_THRESHOLD = 0.5  # model wieloetykietowy: ponizej progu dla wszystkich emocji -> "none"


# ---------------------------------------------------------------- polaczenie

def connect() -> Connection:
    load_dotenv(os.path.join(HERE, ".env"))
    token = os.getenv("CLARIN_API_TOKEN", "").strip()
    if not token:
        sys.exit("Brak klucza: uzupelnij CLARIN_API_TOKEN w pliku .env")
    return Connection(api_token=token)  # naglowek API-TOKEN


RATE_LIMIT_STATS = {"hits": 0, "waited_s": 0.0}


def call_emotagger(conn: Connection, text: str, max_retries: int = 20):
    """Jedno wywolanie synchronicznego endpointu /tasks/run/.

    CLARIN limituje zapytania (HTTP 429 + Retry-After, ok. 30 s). Przy 429 czekamy i ponawiamy;
    mierzony jest WYLACZNIE udany request, wiec czekanie na limit nie zawyza czasu klasyfikacji.
    Zwraca (raw_bytes, czas_udanego_requestu_s)."""
    for _ in range(max_retries):
        t0 = time.perf_counter()
        r = requests.post(
            f"{conn.base_url}{Connection.API_ENDPOINTS['tasks']['run']}",
            headers=conn.headers(),
            json={"application": "lpmn_client", "task": LPMN, "input": text, "media_type": "text"},
            timeout=120,
        )
        elapsed = time.perf_counter() - t0
        if r.status_code == 429:
            wait = float(r.headers.get("retry-after", 30)) + 1
            RATE_LIMIT_STATS["hits"] += 1
            RATE_LIMIT_STATS["waited_s"] += wait
            print(f"    429 rate limit -> czekam {wait:.0f} s", file=sys.stderr)
            time.sleep(wait)
            continue
        r.raise_for_status()
        if find_scores(r.content) is None:
            raise RuntimeError(f"Nieoczekiwana odpowiedz: {r.content[:300]!r}")
        return r.content, elapsed
    raise RuntimeError("Przekroczono limit ponowien (429)")


# ---------------------------------------------------------------- parsowanie

def _iter_json(raw: bytes):
    txt = raw.decode("utf-8", errors="replace").strip()
    try:
        yield json.loads(txt)
        return
    except json.JSONDecodeError:
        pass
    for line in txt.splitlines():
        line = line.strip()
        if line:
            try:
                yield json.loads(line)
            except json.JSONDecodeError:
                pass


def _collect(obj, acc, parent_text=""):
    """Rekurencyjnie zbiera slowniki zawierajace etykiety emocji/wydzwieku.
    Format API: {"data": [{"text": ..., "emotions": {"joy": .., ..., "neutral": ..}}, ...]}"""
    if isinstance(obj, dict):
        low = {str(k).lower(): v for k, v in obj.items()}
        text = low["text"] if isinstance(low.get("text"), str) else parent_text
        if sum(k in low for k in LABELS) >= 3:
            acc.append((text, {k: float(low[k]) for k in LABELS if k in low}))
            return
        for v in obj.values():
            _collect(v, acc, text)
    elif isinstance(obj, list):
        for v in obj:
            _collect(v, acc, parent_text)


def find_scores(raw: bytes):
    """Zwraca (scores: dict, n_chunks) albo None. Przy wielu fragmentach - srednia wazona dlugoscia."""
    chunks = []
    for obj in _iter_json(raw):
        _collect(obj, chunks)
    if not chunks:
        return None
    if len(chunks) == 1:
        return chunks[0][1], 1
    weights = [max(len(t), 1) for t, _ in chunks]
    total = sum(weights)
    scores = {k: sum(w * c.get(k, 0.0) for w, (_, c) in zip(weights, chunks)) / total for k in LABELS}
    return scores, len(chunks)


# ---------------------------------------------------------------- main

def load_texts():
    return {os.path.basename(p): open(p, encoding="utf-8").read().strip() for p in glob.glob(DATA_GLOB)}


def hardware_meta():
    cpu = ""
    try:
        with open("/proc/cpuinfo") as f:
            cpu = next((l.split(":", 1)[1].strip() for l in f if l.startswith("model name")), "")
    except OSError:
        pass
    return {
        "timestamp_utc": datetime.now(timezone.utc).isoformat(),
        "platform": platform.platform(),
        "python": platform.python_version(),
        "cpu": cpu or platform.processor(),
        "cpu_count": os.cpu_count(),
        "endpoint": Connection.BASE_API_URL,
        "lpmn": LPMN,
        "time_includes_network": True,
        "note": "Model dziala na serwerze CLARIN-PL; lokalny sprzet ma wplyw pomijalny, "
                "czas zalezy od sieci i obciazenia kolejki CLARIN.",
    }


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--runs", type=int, default=3, help="liczba pomiarow na tekst (mediana)")
    ap.add_argument("--limit", type=int, default=0, help="przetworz tylko N pierwszych tekstow (test)")
    ap.add_argument("--no-cache", action="store_true", help="ignoruj zapisane odpowiedzi w clarin_raw/")
    args = ap.parse_args()

    with open(INPUT_CSV, encoding="utf-8", newline="") as f:
        reader = csv.DictReader(f, delimiter="\t")
        in_fields = reader.fieldnames
        rows = list(reader)
    texts = load_texts()
    if args.limit:
        rows = rows[: args.limit]

    os.makedirs(RAW_DIR, exist_ok=True)
    conn = connect()
    print("Zalogowano do CLARIN-PL.")

    meta = hardware_meta()
    # rozgrzewka (pierwsze wywolanie bywa wolniejsze) - nie wliczana do wynikow
    _, meta["warmup_s"] = call_emotagger(conn, "To jest test.")
    print(f"Rozgrzewka: {meta['warmup_s']:.3f} s")

    timings = []
    total_start = time.perf_counter()
    for i, row in enumerate(rows, 1):
        fname = row["filename"]
        text = texts.get(fname, row["data"])
        cache_path = os.path.join(RAW_DIR, fname + ".json")
        cached = None
        if not args.no_cache and os.path.exists(cache_path):
            with open(cache_path, encoding="utf-8") as f:
                cached = json.load(f)
            if len(cached.get("times", [])) < args.runs:
                cached = None

        if cached:
            times, raw = cached["times"], cached["raw"].encode("utf-8")
        else:
            times, raw = [], b""
            for _ in range(args.runs):
                raw, t = call_emotagger(conn, text)
                times.append(t)
            with open(cache_path, "w", encoding="utf-8") as f:
                json.dump({"filename": fname, "times": times,
                           "raw": raw.decode("utf-8", errors="replace")}, f, ensure_ascii=False, indent=1)

        parsed = find_scores(raw)
        if parsed is None:
            print(f"[{i}/{len(rows)}] {fname}: NIE UDALO SIE SPARSOWAC odpowiedzi -> {cache_path}",
                  file=sys.stderr)
            scores, n_chunks = {}, 0
        else:
            scores, n_chunks = parsed

        med = statistics.median(times)
        row["clarin_t"] = f"{med:.15g}"
        for k in LABELS:
            row[f"clarin_{k}"] = f"{scores[k]:.15g}" if k in scores else ""
        if scores:
            row["clarin_sentiment_pred"] = max(SENTIMENTS, key=lambda k: scores.get(k, -1))
            best = max(EMOTIONS, key=lambda k: scores.get(k, -1))
            row["clarin_emotion_pred"] = best if scores.get(best, 0) >= EMOTION_THRESHOLD else "none"
        else:
            row["clarin_sentiment_pred"] = row["clarin_emotion_pred"] = ""
        timings.append({"filename": fname, **{f"run{j + 1}_s": f"{t:.6f}" for j, t in enumerate(times)},
                        "median_s": f"{med:.6f}", "chunks": n_chunks, "cached": bool(cached)})
        print(f"[{i}/{len(rows)}] {fname}: {med * 1000:.0f} ms  "
              f"sent={row['clarin_sentiment_pred']} emo={row['clarin_emotion_pred']}"
              + (" (cache)" if cached else ""))

    meta["wall_time_total_s"] = time.perf_counter() - total_start
    all_runs = [float(t[k]) for t in timings for k in t if k.startswith("run")]
    meta["sum_of_medians_s"] = sum(float(t["median_s"]) for t in timings)
    meta["median_per_text_s"] = statistics.median(float(t["median_s"]) for t in timings)
    meta["n_texts"] = len(timings)
    meta["runs_per_text"] = args.runs
    meta["min_run_s"], meta["max_run_s"] = min(all_runs), max(all_runs)
    meta["emotion_threshold"] = EMOTION_THRESHOLD
    meta["rate_limit_429_hits"] = RATE_LIMIT_STATS["hits"]
    meta["rate_limit_wait_s"] = RATE_LIMIT_STATS["waited_s"]
    meta["timing_method"] = ("POST /tasks/run/ (synchroniczny), perf_counter wokol udanego requestu; "
                             "oczekiwanie na limit 429 nie jest wliczane")

    new_fields = ["clarin_t"] + [f"clarin_{k}" for k in LABELS] + ["clarin_sentiment_pred", "clarin_emotion_pred"]
    with open(OUTPUT_CSV, "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=in_fields + new_fields, delimiter="\t", lineterminator="\n")
        w.writeheader()
        w.writerows(rows)
    with open(TIMINGS_CSV, "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(timings[0].keys()), delimiter="\t", lineterminator="\n")
        w.writeheader()
        w.writerows(timings)
    with open(META_JSON, "w", encoding="utf-8") as f:
        json.dump(meta, f, ensure_ascii=False, indent=2)

    print(f"\nZapisano: {OUTPUT_CSV}\n          {TIMINGS_CSV}\n          {META_JSON}")
    print(f"Mediana na tekst: {meta['median_per_text_s'] * 1000:.0f} ms, "
          f"suma median: {meta['sum_of_medians_s']:.2f} s")


if __name__ == "__main__":
    main()
