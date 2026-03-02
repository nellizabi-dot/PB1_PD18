# PB1_PD18 – Continuous Integration ar GitHub Actions

## Projekta apraksts
Šis projekts izveidots praktiskā darba **PB1_PD18** ietvaros. Projekta mērķis ir demonstrēt
nepārtrauktās integrācijas (Continuous Integration – CI) pamatus, izmantojot **GitHub Actions**.

Projektā ir vienkārša Python programma ar automatizētiem testiem, kas tiek palaisti automātiski
pēc katra koda izmaiņu iesniegšanas GitHub repozitorijā.

---

## Funkcionalitāte
- Python funkcija, kas veic divu skaitļu saskaitīšanu
- Automatizēti testi, izmantojot `unittest`
- CI konfigurācija ar GitHub Actions
- Automātiska testu palaišana pēc katra `push`

---

## Projekta struktūra
PB1_PD18_Zabinako_Nelli/
├── kalkulators.py
├── test_kalkulators.py
├── README.md
├── ci_refleksija.md
├── atskaite_PB1_PD18.md
└── .github/
    └── workflows/
        └── main.yml

## Continuous Integration (CI)
Projekts izmanto GitHub Actions.
Pēc katra push:
- tiek iestatīta Python vide
- tiek palaisti automatizētie testi
- ja tests neiziet, CI statuss ir sarkans
- ja visi testi iziet, CI statuss ir zaļš

## Definition of Done (DoD)
Uzdevums tiek uzskatīts par pabeigtu, ja:
- Programmas kods ir augšupielādēts GitHub
- Ir izveidoti automatizēti testi
- Visi testi iziet CI vidē
- GitHub Actions statuss ir zaļš
- Dokumentācija ir aizpildīta

## Autors
Nelli Zabiņako  
Programmēšanas tehniķis