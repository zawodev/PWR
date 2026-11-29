--slajd 1 ----

Dzień dobry. Przedstawiam wyniki przeglądu literatury do pracy magisterskiej „Wykorzystanie algorytmów genetycznych do optymalizacji przejazdu pojazdu w symulowanych środowiskach deterministycznych”, realizowanej pod opieką dr. hab. inż. Michała Przewoźniczka, prof. uczelni.

--slajd2 ----

Prezentacja ma sześć części: tło pracy, cel, pytania postawione literaturze, metodykę przeglądu, odpowiedzi na pytania badawcze i lukę badawczą, którą ma wypełnić moja praca.

--slajd4 ----

Problem, którym się będę zajmował, czyli problem wyznaczania najszybszego przejazdu (trasy przejazdu) przy pewnych ograniczeniach dynamiki pojazdu i otoczenia pojawia się w wielu dziedzinach, takich jak: w wyścigach pojazdów autonomicznych (przykład roborace ze zdjęcia) - takie pojazdy znają dokładnie trasę po której będą się poruszać i znalezienie optymalnej linii wyścigowej jest tutaj kluczowe, także przy planowaniu trajektorii statków kosmicznych i robotów, przykładowo w pracach Senchun Chai oraz Chena i Zhanga z IEEE Transactions on Cybernetics, o których powiem później a także w grach i symulatorach wyścigowych, na których później trenują między innymi kierowcy formuły 1.

Moja motywacja przy wyborze tego tematu wynika zarówno z zamiłowania do algorytmów genetycznych oraz zafascynowania grami wyścigowymi, ale także z prostej obserwacji którą przeprowadziłem, na temat obecnego stanu nauki i obecnie wykorzystywanych metod w tym obszarze, o czym powiem w dalszej części prezentacji, obecne metody mają swoje ograniczenia i widzę pewną lukę którą można dla tej dziedziny zbadać.


--slajd5 ----

Problem w mojej pracy jest zdefiniowany w symulacji deterministycznej. Genotyp to sekwencja akcji: przy przykładowo 60 akcjach na sekundę i limicie 30 sekund jest to 1800 genów, a każdy gen to 4 bity - gaz, hamulec, lewo, prawo – czyli 16 możliwych wartości. 

Symulator to deterministyczny silnik 2D: ta sama sekwencja wejść zawsze daje ten sam przejazd. Przystosowanie to postęp na trasie, od zera na starcie do jedynki na mecie, a przejazdy ukończone porównuje się czasem.

--slajd7 ----

Celem pracy jest zaproponowanie nowego optymalizatora opartego na idei algorytmu genetycznego, skuteczniejszego od standardowego GA i innych algorytmów state of the art w optymalizacji przejazdu w deterministycznym środowisku symulowanym. W eksperymentach planowałem porównać standardowy GA, P3, GOMEA i optymalizator autorski, przy tym samym budżecie ewaluacji na tym samym zestawie tras.

--slajd9 ----

Literaturze postawiłem trzy pytania. 

Pierwsze: jakie podejścia ewolucyjne stosuje się do optymalizacji przejazdu i jak koduje się w nich rozwiązanie. 

Drugie: w jakich środowiskach i jak ocenia się oraz porównuje te metody – to ważne dla zaplanowania eksperymentów. 

Trzecie, najważniejsze dla luki badawczej: czy operatory tych metod wykorzystują strukturę problemu – chronologię sterowań i zależności między genami.

--slajd11 ----

Do przeglądu włączałem prace, w których optymalizowana jest trajektoria, linia wyścigowa lub sekwencja sterowań pojazdu, kryterium jest czas lub postęp, stosowana albo porównywana jest metoda populacyjna, a ocena odbywa się w symulacji. Wykluczałem optymalizację konstrukcji i nastaw pojazdu, ewolucję sterowników typu sieci neuronowe – bo tam optymalizuje się politykę, a nie przejazd – kryteria energetyczne i paliwowe, manipulatory oraz materiały bez treści.

--slajd12 ----

Przeszukałem bazy Scopus i IEEE Xplore, z dostępem przez PWr, 14 listopada 2026 roku, bez ograniczeń czasowych. Web of Science był niedostępny – logowanie instytucjonalne kończyło się błędem – więc nie został uwzględniony. 

Przegląd raportuję według wytycznych PRISMA dla przeglądów zakresowych, a przepływ prac przedstawiam na diagramie PRISMA 2020.

--slajd13 ----

Słowa kluczowe obejmowały warianty algorytmów ewolucyjnych, terminy związane z problemem – optymalizacja trajektorii, linia wyścigowa, czas okrążenia, sterowanie czasooptymalne – oraz środowiska: pojazdy, gry wyścigowe, TORCS i Trackmanię. Osobno szukałem prac o uczeniu powiązań i o ewolucji w horyzoncie przesuwnym.

--slajd14 ----

Dwie główne kwerendy: pierwsza łączy algorytmy ewolucyjne z terminami wyścigowymi – linia wyścigowa, czas okrążenia, gry wyścigowe, TORCS, Trackmania. Druga, ograniczona do tytułów, łączy algorytmy ewolucyjne z optymalizacją trajektorii i sterowaniem czasooptymalnym dla pojazdów, statków kosmicznych i robotów. Trzy kwerendy uzupełniające dotyczyły uczenia powiązań i algorytmów P3 oraz GOMEA, Trackmanii oraz fizycznego problemu komiwojażera i ewolucji w horyzoncie przesuwnym. Kwerendy uruchomiono w Scopusie i w odpowiedniej składni w IEEE Xplore.

--slajd15 ----

Z 630 rekordów – 422 ze Scopusa i 208 z IEEE Xplore – usunąłem 115 duplikatów. Po przeglądzie tytułów i abstraktów 515 rekordów do dalszej oceny zakwalifikowałem 38 prac; jednej nie udało się pozyskać. Z 37 ocenionych wykluczyłem 17: pięć ze względu na kryterium energetyczne lub paliwowe, pięć bez metody ewolucyjnej – na przykład wyłącznie przeszukiwanie drzewa Monte Carlo – trzy, w których algorytm ewolucyjny jest jedynie pomocniczy wobec metody gradientowej, trzy bez dynamiki pojazdu lub dotyczące kolejności punktów zamiast ruchu, oraz jeden opis konkursu. Do przeglądu włączyłem 20 prac.

--slajd16 ----

1. Aly i in., 2023 – nowy algorytm Coronavirus Optimization planuje trajektorię samochodu (BMW i3) na dwóch prostych torach, minimalizując czas i zużycie energii. Porównany z GA i Grey Wolf: najlepszy koszt dał Grey Wolf, Coronavirus był podobny do GA, ale szybszy obliczeniowo.
2. Aydin i Temeltas, 2004 – ewolucja różnicowa dobiera prędkości na kolejnych łukach zadanej ścieżki robota mobilnego Nomad 200 tak, żeby przejazd był najkrótszy. Modele rozmyte przyspieszają obliczenia; test na prawdziwym robocie.
3. Baleato Varela i Irlinger, 2017 – symulacja minimalnego czasu okrążenia: model kierowcy + symulator + GA z nową funkcją kary. Wyniki zweryfikowane pomiarami na prawdziwym torze.
4. Bevilacqua i in., 2017 – linia wyścigowa opisana punktami kontrolnymi, zakręty optymalizowane osobno i łączone na prostych (Silverstone, Barcelona). Porównali fmincon, GA i PSO: najlepszy był PSO, GA wypadł najsłabiej.
5. Botta i in., 2012 – linia wyścigowa z połączonych krzywych Béziera optymalizowana GA w TORCS; pokonała bota Simplix na 4 torach. Pokazali, że o wyniku decyduje niewiele genów – na środku i wyjściu z zakrętu.
6. Cardamone i in., 2010 – GA w każdej sekcji toru dobiera wagę między ścieżką najkrótszą a ścieżką o minimalnej krzywiźnie; ocena pełną symulacją w TORCS. Lepiej niż bot Simplix na 8 z 11 torów.
7. Chai i in., 2020 – NSGA-III na sekwencji 400 zmiennych sterujących dla wejścia pojazdu kosmicznego w atmosferę, z trzema strategiami obsługi ograniczeń. Lepsza zbieżność i front Pareto niż inne algorytmy wielokryterialne.
8. Gamal i in., 2026 – linia wyścigowa dla dwóch aut na Monzie z uwzględnieniem zużycia opon (model 3 DOF, opona Pacejki). Najlepszy czas dał PSO (76,17 s); uczenie ze wzmocnieniem było o 3,5% wolniejsze, ale liczyło się 60 razy szybciej.
9. Hojaji i in., 2026 – dane z 1180 okrążeń 135 kierowców w symulatorze; uczenie maszynowe wybrało najważniejsze wskaźniki telemetrii, a algorytm ewolucyjny je optymalizował. Wygenerowane okrążenia były szybsze od najlepszych ludzkich.
10. Klapálek i in., 2021 – każdy segment toru odwzorowany na kwadrat jednostkowy (Matryoshka mapping), więc GA zawsze tworzy linię mieszczącą się w torze. O 2,5% szybciej niż wcześniejsza metoda, która często nie znajdowała żadnej dopuszczalnej linii.
11. Klapálek i in., 2026 – rozwinięcie poprzedniej pracy: CMA-ES i segmentacja izochroniczna, a uczenie iteracyjne dopasowuje śledzenie linii do nieznanego tarcia. Uwzględnienie warunków skraca czas okrążenia o dodatkowe 14%.
12. Maniowski, 2016 – wielokryterialny GA dobiera 16 parametrów działań kierowcy (gaz, hamulec, kierownica) w bardzo dokładnym modelu BMW E36 z temperaturą opon. Odcinek o 5% szybciej; różne strategie dla zimnych i ciepłych opon.
13. Molina-Pérez i in., 2025 – uproszczony model prędkości z krzywizny i tarcia pozwala na bardzo szybką ocenę linii (Norisring). DE okazała się lepsza i stabilniejsza od GA – 20 uruchomień, test Wilcoxona.
14. Nallaperuma i in., 2014 – EVOR: algorytm ewolucyjny steruje samochodem na bieżąco, traktując wyścig jak dynamiczny problem optymalizacji. Pokonał najlepsze ówczesne sterowniki AI na wielu torach.
15. O’Kelly i in., 2020 – TUNERCAR: CMA-ES z populacją 10 tysięcy optymalizuje naraz linię, parametry auta i regulatora w deterministycznym symulatorze 2D bolidu F1/10. Do 21% szybciej niż rozwiązania ekspertów.
16. Perez i in., 2013 – gra PTSP: porównanie ewolucji sekwencji akcji z makroakcjami w horyzoncie przesuwnym z przeszukiwaniem drzewa MCTS. MCTS lepsze przy drobnych akcjach, ewolucja przy grubszych.
17. Ribeiro i in., 2008 – GA dobiera profile przyspieszeń pojazdu, a trajektoria powstaje z ich całkowania. Startując od osi toru skrócili czas okrążenia o około 10%.
18. Samothrakis i in., 2014 – CMA-ES optymalizuje wektory akcji ciągłych w horyzoncie przesuwnym (m.in. Lunar Lander, akcja trwa 7 kroków). Wypadł lepiej niż konkurencyjna metoda planowania T-HOLOP.
19. Vrajitoru, 2019 – krótka praca: GA optymalizuje trajektorię na torze, minimalizując skręcanie lub dystans. Porównanie z trajektorią wyliczoną proceduralnie i jej wygładzoną wersją.
20. Wachter i in., 2026 – linia jako krzywa NURBS optymalizowana CMA-ES, a powtarzające się błędy regulatora korygują ograniczenia w miejscach, gdzie powstają. W symulacji do 17% szybciej niż linia o minimalnej krzywiźnie; test na bolidzie F1Tenth.

--slajd18 ----

Pierwsze pytanie: jakie podejścia ewolucyjne się stosuje i jak koduje się rozwiązanie w tych 20 pracach podzieliłem według tego, co jest genotypem:
1. Pierwsza i największa grupa – 12 prac – koduje geometrię linii wyścigowej: punkty albo krzywe w obrębie toru. Prędkość i czas liczy dopiero model lub symulator.
2. Druga grupa – 3 prace – optymalizuje sterowania kierowcy z góry: przebiegi gazu, hamulca, kierownicy albo przyspieszenia. To jest najbliżej mojego podejścia.
3. Trzecia grupa – 3 prace – to ewolucja w horyzoncie przesuwnym: osobnik to krótka sekwencja akcji na kilka kroków naprzód, optymalizowana na bieżąco.
4. Dwie pozostałe prace – Chai i Aydin – dotyczą trajektorii pojazdu kosmicznego i robota, pasują ciut mniej ale mają ciekawe elementy

Najważniejsza obserwacja: nikt nie koduje całego przejazdu jako długiej sekwencji dyskretnych wejść, tak jak ja (co oznacza że podejście jest albo błędne albo niezbadane) 

--slajd19 ----

1. Cardamone i in. (2010): tor podzielony na sekcje; w każdej GA dobiera wagę między ścieżką najkrótszą a ścieżką o minimalnej krzywiźnie. Ocena pełną symulacją w TORCS, 11 torów. Lepiej niż bot Simplix na 8 z 11 torów; wniosek – różne fragmenty toru potrzebują różnych podejść
2. Klapálek i in. (2021): każdy segment toru odwzorowany na kwadrat jednostkowy, więc każdy osobnik jest dopuszczalną linią. Starsza metoda z przekrojami często nie znajdowała żadnej dopuszczalnej linii; ta – zawsze. Wynik: 2,5% szybciej. W pracy z 2026 r. ten sam zespół użył CMA-ES i uczenia iteracyjnego, które dopasowuje linię do nieznanego tarcia – dodatkowe 14%.
3. Botta i in. (2012): linia z połączonych krzywych Béziera, GA, TORCS – lepiej niż Simplix na wszystkich 4 torach. Ważny wniosek z analizy: o wyniku decyduje niewiele genów – punkty w środku i na wyjściu z zakrętu; geny na prostych prawie nic nie zmieniają.

3.1. Wachter i in. (2026): krzywa NURBS optymalizowana przez CMA-ES; w symulacji do 17% szybciej niż linia o minimalnej krzywiźnie i niż kodowanie Klapálka; test na prawdziwym modelu bolidu F1Tenth.

4. Prędkość z modelu: Molina-Pérez i in. liczą maksymalną prędkość z krzywizny i tarcia, co daje bardzo szybką ocenę – 100 tysięcy ewaluacji w około półtorej minuty.

--slajd20 ----

1. Maniowski (2016): wielokryterialny GA dobiera 16 parametrów opisujących, jak kierowca używa hamulca, gazu i kierownicy na odcinku z zakrętem. Bardzo dokładny model BMW E36 z temperaturą opon. Wynik: odcinek o 5% szybciej, 4% wyższa prędkość wyjścia; inne strategie dla zimnych i ciepłych opon.
2. Ribeiro i in. (2008): GA dobiera profile przyspieszeń; trajektoria powstaje jako ich skutek. Startując od osi toru, skrócili czas okrążenia o około 10%.

2.1. Baleato Varela i Irlinger (2017): model kierowcy połączony z symulacją i GA, z funkcją kary dla złych przejazdów; wyniki potwierdzone na prawdziwym torze.

3. Perez i in. (2013): gra PTSP – statek z bezwładnością ma odwiedzić punkty jak najszybciej. Porównali ewolucję sekwencji akcji z makroakcjami z przeszukiwaniem drzewa MCTS: MCTS lepsze przy drobnych akcjach, ewolucja – przy grubszych.

3.1. Nallaperuma i in. (2014), EVOR: algorytm ewolucyjny steruje samochodem na bieżąco w grze wyścigowej i pokonał najlepsze ówczesne sterowniki.

4. Samothrakis i in. (2014): CMA-ES optymalizuje wektor akcji w horyzoncie przesuwnym, m.in. w grze Lunar Lander, gdzie każda akcja trwa 7 kroków; wypadł lepiej niż konkurencyjna metoda planowania.
-----
Wniosek: te prace są najbliżej mnie, ale albo mają kilkanaście parametrów, albo krótki horyzont – nikt nie optymalizuje całego przejazdu krok po kroku.

--slajd21 ----

Jakie algorytmy się stosuje.
1. Algorytm genetyczny jest najczęstszy – Cardamone, Botta, Ribeiro, Maniowski, Klapálek. Vrajitoru (2019) używa GA do minimalizacji skręcania lub dystansu, nie samego czasu.
2. Ewolucja różnicowa: u Moliny-Péreza wyraźnie lepsza od GA (20 uruchomień, test statystyczny); Aydin dobiera nią prędkości na kolejnych łukach ścieżki robota Nomad 200, minimalizując czas.
3. CMA-ES: TUNERCAR (O’Kelly) optymalizuje naraz linię, parametry auta i regulatora – populacja 10 tysięcy, do 21% szybciej niż rozwiązania ekspertów. Do tego Samothrakis, Klapálek 2026 i Wachter.
4. PSO (Particle Swarm Optimization) i inne metaheurystyki: Bevilacqua porównał Matlabowe fmincon, GA i PSO – najlepszy był PSO, GA wypadł najgorzej. Gamal: PSO 76,17 s, lepiej niż GA, ale uczenie ze wzmocnieniem liczy się 60 razy szybciej. Aly: nowy algorytm Coronavirus porównany z GA i Grey Wolf na prostych torach.
5. Chai i in. (2020) – praca z karty tematu: NSGA-III na sekwencji 400 zmiennych sterujących dla wejścia pojazdu w atmosferę, z obsługą ograniczeń; sterowania trzeba było wygładzać.
6. Hojaji i in. (2026): dane 135 kierowców w symulatorze; uczenie maszynowe wybrało najważniejsze wskaźniki telemetrii, a algorytm ewolucyjny je optymalizował, generując okrążenia szybsze od najlepszych ludzkich.

--slajd22 ----

Drugie pytanie: w jakich środowiskach i jak się te metody ocenia i porównuje. To ważne, bo na tej podstawie planuję własne eksperymenty.

--slajd23 ----

1. Środowiska: TORCS – darmowy symulator wyścigów 3D używany w konkursach AI; PTSP (physical TSP) – prosta gra 2D, w której statek musi odwiedzić punkty; Lunar Lander – lądowanie modułu.
2. Modele matematyczne i fizyczne pojazdu: od masy punktowej (Molina-Pérez), przez model bolidu F1/10 w skali 1:10 (Klapálek, O’Kelly), po dynamiczny model z oponą Pacejki i zużyciem opon (Gamal).
3. Przejazd ocenia się albo pełną symulacją okrążenia – dokładnie, ale drogo – albo szacowaniem czasu z modelu prędkości – tanio, ale mniej dokładnie. Botta porównał oba sposoby. 

--slajd24 ----

Jak się porównuje. 
1. Z wcześniejszymi metodami i sterownikami: Cardamone lepiej niż bot Simplix na 8 z 11 torów, Klapálek 2,5% szybciej niż poprzednia metoda.
2. Między algorytmami: w bezpośrednich porównaniach podstawowy GA przegrywa – z ewolucją różnicową u Moliny-Péreza, z PSO u Bevilacquy, z PSO i HHO u Gamala. To dla mnie argument, że sam GA nie wystarczy i potrzebny jest lepszy optymalizator genetyczny.
3. Z przeszukiwaniem drzewa i planowaniem: Perez – ewolucja kontra MCTS ( Monte Carlo Tree Searc) w PTSP (PHYSICAL tsp); Samothrakis – CMA-ES kontra T-HOLOP (Truncated Hierarchical

3.1. Open Loop Planning). – otwarta pętla to że pojazd odtwarza inputy z kartki, zamknięta to że reaguje na podstawie tego co widzi (poradzi sobie na innej trasie tez)

4. Słabość dziedziny: brak wspólnego zbioru instancji, zwykle jeden lub kilka torów i różne budżety. Tylko Molina-Pérez stosuje równy budżet, 20 uruchomień i test statystyczny; autorzy TUNERCAR sami piszą, że nie porównali innych optymalizatorów. Dlatego planuję losowo generowane trasy i równy budżet ewaluacji.

--slajd25 ----

Trzecie pytanie, najważniejsze dla luki: czy operatory wykorzystują strukturę problemu – położenie na torze, czas i zależności między genami.

--slajd26 ----

1. Struktura przestrzenna – tak. Cardamone i Bevilacqua dzielą tor na fragmenty optymalizowane osobno; Klapálek 2026 dzieli go izochronicznie (niezależnie od długości toru mamy tą samą ilość „punktów uwagi”); Klapálek 2021 tak koduje linię, żeby zawsze mieściła się w torze.
2. Struktura czasowa – tylko częściowo: krótki horyzont przesuwny (Perez, Nallaperuma) i powtarzanie akcji przez kilka kroków dla uproszczenia przestrzeni rozwiązań duplikujemy gen 01->01010101 (Samothrakis).
----
Ale operatory krzyżowania zawsze działają po pozycji w genotypie – nikt nie krzyżuje według czasu ani według stanu pojazdu.

--slajd27 ----

Zależności między genami. 
1. W żadnej z 20 prac nie ma uczenia powiązań; osobna kwerenda o linkage learning, optimal mixing, P3 i GOMEA nie dała żadnej pracy spełniającej kryteria.
2. Uczenie powiązań wykrywa, które geny działają razem, i mieszając osobniki przenosi całe takie grupy naraz – tak działają P3 (Goldman i Punch) i GOMEA (Thierens i Bosman). Testowano je jednak głównie na problemach dyskretnych i zbiorach testowych.
3. Prace zespołu promotora pokazują, że zależności bywają kierunkowe – jeden gen wpływa na drugi, ale nie odwrotnie. W sekwencji sterowań tak jest z natury.
Dodatkowo Botta pokazał, że w linii wyścigowej tylko część genów naprawdę się liczy. Oba fakty sugerują, że uczenie powiązań może tu dużo dać – i to właśnie chcę sprawdzić.

--slajd29 ----

Luka badawcza: brakuje optymalizatora genetycznego, który dla deterministycznej symulacji pojazdu optymalizuje pełną sekwencję dyskretnych sterowań, wykorzystuje chronologiczne, kierunkowe zależności między genami i stan symulacji w operatorach krzyżowania – oraz rzetelnego porównania takiego podejścia ze standardowym GA, P3 i GOMEA przy równym budżecie. Tę lukę ma wypełnić moja praca.