# Praktiskā darba atskaite

---

## 1. Vispārīgā informācija

- Vārds, Uzvārds: Nelli Zabiņako
- Grupa: Programmēšanas tehniķis
- Praktiskā darba kods: PB1_PD18 – Continuous Integration (CI) ar GitHub Actions
- Datums: 02.03.2026

---

## 2. Darba mērķis

Praktiskā darba mērķis bija apgūt nepārtrauktās integrācijas (Continuous Integration – CI) pamatus, izmantojot GitHub Actions. Darba laikā tika attīstītas prasmes darbā ar GitHub repozitoriju, automatizētu testu izpildi, CI konfigurēšanu un izpratne par testu nozīmi programmatūras kvalitātes nodrošināšanā.

---

## 3. Izmantotā vide un rīki

- Operētājsistēma: Windows 11
- Programmas / rīki: 
   - Visual Studio Code
   - Git
   - GitHub
- Versijas:
   - Python 3.x
   - Papildu servisi:
   - GitHub Actions (CI)
   
---

## 4. Uzdevumu izpilde

### 4.1. Uzdevums 1 – GitHub repozitorija izveide un darba plānošana

**Ko darīju:**
Izveidoju jaunu GitHub repozitoriju PB1_PD18 darbam. Repozitorijā tika izveidoti vairāki Issues, kas atspoguļoja darba soļus (programmas izveide, testu rakstīšana, CI konfigurēšana, dokumentācija).

**Izmantotās darbības:**
- GitHub repozitorija izveide
- Issues izveide un aizvēršana pēc uzdevumu izpildes

**Rezultāts:**
Izveidots strukturēts repozitorijs ar saprotamu darba gaitu.

---

### 4.2. Uzdevums 2 – Programmas izveide

**Ko darīju:**
Izveidoju Python failu `kalkulators.py` ar funkciju, kas veic divu skaitļu saskaitīšanu.

**Izmantotās darbības:**
- Python funkcijas izveide
- Koda saglabāšana GitHub repozitorijā

**Rezultāts:**
Programma korekti veic saskaitīšanas darbību.

---

### 4.3. Uzdevums 3 – Testu izveide

**Ko darīju:**
Izveidoju testu failu `test_kalkulators.py`, izmantojot unittest, lai pārbaudītu funkcijas pareizu darbību.

**Izmantotās darbības:**
- unittest bibliotēkas izmantošana
- Testu palaišana lokāli

**Rezultāts:**
Tests veiksmīgi pārbauda programmas funkcionalitāti.

---

### 4.4. Uzdevums 4 – CI konfigurēšana ar GitHub Actions

**Ko darīju:**
Izveidoju GitHub Actions konfigurācijas failu `main.yml`, lai testi tiktu automātiski palaisti pēc katra push.

**Izmantotās darbības:**
- .github/workflows/main.yml izveide
- Python vides iestatīšana
- Testu palaišana ar python -m unittest discover

**Rezultāts:**
CI darbojas korekti un automātiski pārbauda kodu.

---

### 4.5. Uzdevums 5 – CI eksperimentēšana

**Ko darīju:**
Apzināti sabojāju testu, veicu commit un push, lai novērotu CI kļūdas (sarkans statuss). Pēc tam salaboju testu un atkārtoti palaidu CI.

**Rezultāts:**
Tika novērots gan neveiksmīgs, gan veiksmīgs CI izpildes rezultāts.

---

## 5. Problēmas un to risinājumi

**Problēmas apraksts:**
Sākotnēji tests CI vidē neizpildījās, jo bija kļūdaini norādīts testu palaišanas ceļš.

**Kļūdas ziņojums:**
Testi netika atrasti (Ran 0 tests).

**Risinājums:**
Tika koriģēta testu palaišanas komanda uz python -m unittest discover.

**Ko no tā iemācījos:**
CI konfigurācijā ir svarīgi precīzi norādīt komandas un ceļus.

---

## 6. Secinājumi

**Ko jaunu iemācījos šajā darbā?**
Iemācījos konfigurēt CI ar GitHub Actions un saprast automatizētu testu nozīmi.

**Kas bija grūtākais?**
CI konfigurācijas faila sākotnējā izveide.

**Kas izdevās vislabāk?**
CI eksperimentēšana ar kļūdainiem un labotiem testiem.

**Ko darītu citādi nākamreiz?**
Uzreiz pārbaudītu CI konfigurāciju ar nelieliem testiem.

---

## 7. Pašvērtējums

|           Kritērijs         |	Maks. punkti | Mani punkti |
|-----------------------------|--------------|-------------|
| Programmas izveide          |     20       |	   20      |
| Testu izveide               | 	20       |     20      |
| CI konfigurācija            | 	30       |	   30      |
| CI eksperiments             |  	20       |     20      |
| Dokumentācija un refleksija |  	10       | 	   10      |

Kopā punkti: 100 / 100

---

## 8. Pielikumi

- `kalkulators.py` – programmas kods
- `test_kalkulators.py` – automatizētie testi
- `.github/workflows/main.yml` – CI konfigurācija
- `ci_refleksija.md` – CI refleksija 