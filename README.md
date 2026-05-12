<h2> Hvem følger deg tilbake? <h2/>
Et lite Python‑script som analyserer Instagram‑dataene dine og finner ut hvem du følger som ikke følger deg tilbake.

Prosjektet bruker de offisielle datafilene du får når du laster ned Instagram‑informasjonen din via “Download Your Information”.

Funksjoner
Leser following.json og followers_1.json fra Instagram‑eksporten

Støtter begge formatene Instagram bruker (både relationships_following og string_list_data)

Finner alle brukere du følger som ikke følger deg tilbake

Viser resultatet i terminalen

📁 Struktur
Code
/VScode
│
├── instagram.py      # Hovedscriptet
├── .gitignore        # Ignorerer alle JSON/ZIP-filer med persondata
└── README.md         # Denne filen
Personvern
Dette prosjektet er laget for å kjøres lokalt.
Følger‑dataene dine ligger i Instagram‑eksporten og blir aldri lastet opp til GitHub.

Hvordan bruke scriptet
Last ned Instagram‑dataene dine fra:
Innstillinger --> Kontosenter --> eksporter informasjonen din --> opprett eksport
her velger du din instagram konto --> eksporter til enhet --> tilpass informasjon --> her velger du kun følgere og følger 
--> datoperiode --> hele tiden --> format --> json

det kan ta litt tid før dataene er klare for nedlastning, men når man får en mail fra instagram kan man enten gå inn på kontoen der man trykker på "opprett eksport" 
eller gjennom lenken i mailen. 

Legg hele mappen inn i samme mappe som prosjektet, og finn filene:

connections/followers_and_following/following.json

connections/followers_and_following/followers_1.json


Oppdater filstiene i instagram.py:

python
following_path = Path(r"C:\sti\til\following.json")
followers_path = Path(r"C:\sti\til\followers_1.json")
Kjør scriptet:

Code
python instagram.py


