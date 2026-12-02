import json
import random
from highscore_66 import saglaba, paradi_top

def ielade_jautajumus(fails="66_jautajumi.json"):
    try:
        with open(fails, encoding="utf-8") as f:
            return json.load(f)
    except FileNotFoundError:
        print(f"Kļūda: Fails '{fails}' netika atrasts.")
        return []
    except json.JSONDecodeError:
        print(f"Kļūda: Failā '{fails}' ir nepareizs JSON formāts.")
        return []


jautajumi = ielade_jautajumus()

vards = input("Ievadi savu vārdu: ")
izveletie_jautajumi = random.sample(jautajumi, 5)
punkti = 0

for j in izveletie_jautajumi:
    print(f"\n{j['teksts']}")
    for nr, variants in enumerate(j["varianti"], 1):
        print(f"  {nr}. {variants}")

    atbilde = int(input("Atbilde: ")) - 1
    if atbilde == j["pareizais"]:
        punkti += 1

print(f"\n{vards}, tu ieguvi {punkti} no 5 punktiem!")
saglaba(vards, punkti)
paradi_top()