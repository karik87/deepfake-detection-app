INTERVENTION_CARICATURE = [
    {
        "title": "Analiza 1: Anatomia ucha i struktura uzębienia",
        "instruction": "Najedź i kliknij 2 podświetlone strefy na portrecie, aby zbadać typowe błędy generatywne.",
        "image_url": "/static/images/intervention/998.png",
        "hotspots": [
            {
                "x": 16,
                "y": 54,
                "label": "Zniekształcona małżowina uszna",
                "description": "Algorytmy generatywne rzadziej trenują detale boczne głowy. Zwróć uwagę, że wewnętrzne fałdy chrząstki są rozmyte i nienaturalnie zlane, a górna krawędź ucha stapia się z linią włosów."
            },
            {
                "x": 47,
                "y": 69,
                "label": "Asymetria i kształt zębów",
                "description": "Siekacze są lekko przesunięte względem osi nosa, a boczne zęby po lewej stronie mają nienaturalne, trójkątne wcięcia oraz rozmyte przejście w dziąsło."
            }
        ]
    },
    {
        "title": "Analiza 2: Spójność tła i detale garderoby",
        "instruction": "Kliknij obie zaznaczone strefy, aby sprawdzić krawędzie sylwetki i otoczenia.",
        "image_url": "/static/images/intervention/994.png",
        "hotspots": [
            {
                "x": 87,
                "y": 40,
                "label": "Niespójne tło i rozmyte kosmyki",
                "description": "W tle po prawej stronie widoczne są nieokreślone, geometrycznie roztopione kształty nieprzypominające realnych przedmiotów, a pojedyncze pasma włosów zanikają w mgiełce."
            },
            {
                "x": 17,
                "y": 81,
                "label": "Artefakty kolorystyczne na ubraniu",
                "description": "Na fioletowym materiale przy ramieniu pojawiają się nienaturalne, jaskrawopomarańczowe przebarwienia oraz zniekształcony fragment białego ramiączka."
            }
        ]
    },
    {
        "title": "Analiza 3: Biżuteria i tzw. artefakty widmowe",
        "instruction": "Zbadaj 2 zaznaczone obszary w dolnej części twarzy i szyi.",
        "image_url": "/static/images/intervention/993.png",
        "hotspots": [
            {
                "x": 21,
                "y": 58,
                "label": "Sztucznie wtopiony kolczyk",
                "description": "Na płatku ucha znajduje się płaski, ciemny punkt przypominający kolczyk z nienaturalnym cieniowaniem, a tuż pod nim zwisają poszarpane, urwane pasma włosów."
            },
            {
                "x": 25,
                "y": 84,
                "label": "„Widmowy” łańcuszek na szyi",
                "description": "Zza linii żuchwy wyłania się fragment brązowego sznurka lub koralików, który urywa się przy kołnierzyku i nie ma żadnej kontynuacji po drugiej stronie szyi."
            }
        ]
    },
    {
        "title": "Analiza 4: Symetria oprawek okularów i uszu",
        "instruction": "Okulary to jedno z najtrudniejszych wyzwań dla AI. Kliknij obie zaznaczone strefy.",
        "image_url": "/static/images/intervention/988.png",
        "hotspots": [
            {
                "x": 15,
                "y": 43,
                "label": "Asymetria zawiasu i grubości ramki",
                "description": "Lewy zawias okularów tworzy gruby, rozmyty i półprzezroczysty blok o innym kształcie oraz odcieniu niż cienka, ciemna oprawka po prawej stronie."
            },
            {
                "x": 71,
                "y": 53,
                "label": "Różna budowa uszu i zanikający zausznik",
                "description": "Prawe ucho znajduje się na innej wysokości i ma zupełnie inny kształt płatka niż lewe, a prawy zausznik okularów rozmywa się przed dotarciem do ucha."
            }
        ]
    },
    {
        "title": "Analiza 5: Parzystość ozdób i geometria szkieł",
        "instruction": "Kliknij 2 ostatnie strefy kontrolne, aby zakończyć trening detekcji.",
        "image_url": "/static/images/intervention/983.png",
        "hotspots": [
            {
                "x": 26,
                "y": 74,
                "label": "Niedopasowane kolczyki",
                "description": "Z lewej strony widoczny jest duży, okrągły kolczyk ze złotą zawieszką, podczas gdy po prawej stronie pojawia się jedynie cienki, rozmyty haczyk."
            },
            {
                "x": 83,
                "y": 43,
                "label": "Wygięty zausznik i nierówne ramki",
                "description": "Prawy zausznik okularów wygina się pod nienaturalnym kątem i wtapia we włosy, a prawa ramka ma wyraźnie mniejszą wysokość niż lewa."
            }
        ]
    }
]

INTERVENTION_TEXT = [
    {
        "title": "Moduł 1: Spojrzenie i ekspresja mimiczna",
        "instruction": "Najedź i kliknij 2 podświetlone strefy na portrecie, aby poznać fakty z psychologii percepcji twarzy.",
        "image_url": "/static/images/intervention/face_int_1.jpg",
        "hotspots": [
            {
                "x": 39,
                "y": 44,
                "label": "Hipoteza kooperatywnego oka",
                "description": "Ludzie jako jedyni naczelni posiadają wyraźnie odsłoniętą, białą twardówkę wokół tęczówki. Ewolucyjnie ułatwiało to innym osobom śledzenie kierunku naszego wzroku bez konieczności ruchu głową."
            },
            {
                "x": 51,
                "y": 59,
                "label": "Naturalna asymetria mimiki",
                "description": "U większości ludzi lewa strona twarzy (kontrolowana głównie przez prawą półkulę mózgu) wyraża emocje nieco szybciej i intensywniej niż prawa, co nadaje wyrazowi twarzy naturalną dynamikę."
            }
        ]
    },
    {
        "title": "Moduł 2: Anatomia autentycznego uśmiechu",
        "instruction": "Kliknij obie zaznaczone strefy, aby dowiedzieć się, jak mózg odczytuje emocje.",
        "image_url": "/static/images/intervention/face_int_2.jpg",
        "hotspots": [
            {
                "x": 39,
                "y": 30,
                "label": "Mięsień okrężny oka (uśmiech Duchenne’a)",
                "description": "Szczery, spontaniczny uśmiech aktywuje nie tylko mięśnie unoszące kąciki ust, ale także mięsień okrężny oka, który zwęża szparę powiekową i tworzy charakterystyczne linie wokół oczu."
            },
            {
                "x": 48,
                "y": 41,
                "label": "Szybkość rozpoznawania radości",
                "description": "W badaniach nad percepcją twarzy radosny wyraz z odsłoniętymi zębami jest najszybciej i najtrafniej rozpoznawaną ekspresją emocjonalną we wszystkich kulturach."
            }
        ]
    },
    {
        "title": "Moduł 3: Przetwarzanie konfiguracji twarzy",
        "instruction": "Kliknij 2 zaznaczone obszary na portrecie, aby poznać mechanizmy rozpoznawania osób.",
        "image_url": "/static/images/intervention/face_int_3.jpg",
        "hotspots": [
            {
                "x": 38,
                "y": 49,
                "label": "Unikalna budowa małżowiny usznej",
                "description": "Układ fałdów i wgłębień ludzkiego ucha jest indywidualny dla każdego człowieka – podobnie jak linie papilarne – a tkanka chrzęstna małżowiny powoli wydłuża się przez całe dorosłe życie."
            },
            {
                "x": 48,
                "y": 44,
                "label": "Holistyczne postrzeganie twarzy",
                "description": "Zakręt wrzecionowaty w płacie skroniowym mózgu przetwarza twarz jako spójną całość (wzajemne odległości między oczami, nosem i ustami), a nie jako zbiór pojedynczych cech."
            }
        ]
    },
    {
        "title": "Moduł 4: Źrenice, kontakt wzrokowy i struktura skóry",
        "instruction": "Zbadaj 2 zaznaczone strefy, aby przeczytać o reakcjach fizjologicznych twarzy.",
        "image_url": "/static/images/intervention/face_int_4.jpg",
        "hotspots": [
            {
                "x": 56,
                "y": 34,
                "label": "Reakcja źrenic na wysiłek poznawczy",
                "description": "Średnica źrenic zmienia się nie tylko pod wpływem natężenia światła, ale również w reakcji na zaangażowanie uwagi, emocje oraz stopień trudności wykonywanego zadania umysłowego."
            },
            {
                "x": 59,
                "y": 47,
                "label": "Mapa 43 mięśni mimicznych",
                "description": "Ludzka twarz zawiera ponad czterdzieści mięśni przyczepionych bezpośrednio do skóry właściwej, co pozwala na tworzenie tysięcy subtelnych kombinacji wyrazów twarzy."
            }
        ]
    },
    {
        "title": "Moduł 5: Rola brwi i linii włosów w identyfikacji",
        "instruction": "Kliknij 2 ostatnie strefy, aby zakończyć moduł i przejść do testu końcowego.",
        "image_url": "/static/images/intervention/face_int_5.jpg",
        "hotspots": [
            {
                "x": 42,
                "y": 46,
                "label": "Kluczowe znaczenie brwi dla rozpoznawania",
                "description": "Klasyczne eksperymenty percepcyjne wykazały, że cyfrowe usunięcie brwi ze zdjęcia znanej osoby znacznie bardziej utrudnia jej rozpoznanie niż usunięcie samych oczu."
            },
            {
                "x": 49,
                "y": 37,
                "label": "Kontrast czoła i linii włosów",
                "description": "Wysoki kontrast jasności pomiędzy obszarem czoła, brwiami a oczami stanowi dla układu wzrokowego pierwszy punkt orientacyjny podczas błyskawicznej detekcji ludzkiej twarzy w polu widzenia."
            }
        ]
    }
]