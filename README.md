# Viktorīnas spēle

Viktorīnas spēle Python valodā, kas sadalīta moduļos, ielādē jautājumus no JSON faila un saglabā TOP 5 spēlētāju rezultātus CSV failā.

## Projekta faili
* `66.py` — galvenais spēles palaišanas fails.
* `highscore_66.py` — rezultātu saglabāšana un TOP 5 izvade.
* `66_jautajumi.json` — jautājumu datubāze.
* `66_highscore.csv` — spēlētāju rezultātu saraksts.

## Palaišanas instrukcija
1. Pārliecinies, ka datorā ir uzstādīts **Python 3**.
2. Atver termināli projekta mapē.
3. Palaid spēli ar komandu:
   ```bash
   python 66.py
   ```
4. Ievadi savu vārdu un atbildi uz 5 nejauši izvēlētiem jautājumiem, ievadot atbildes numuru (`1`–`3`).

## JSON faila formāta apraksts (`66_jautajumi.json`)
Jautājumi glabājas JSON sarakstā (`[]`), kur katrs elements ir vārdnīca (`{}`) ar trim atslēgām:

* **`teksts`** — jautājuma formulējums.
* **`varianti`**  — atbilžu varianti (4 teksti).
* **`pareizais`** — pareizās atbildes indekss sarakstā `varianti`, skaitot no `0`.
