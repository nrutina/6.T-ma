import json

def ielade_jautajumus(fails="66_jautajumi.json"):
    return json.load(open(fails, encoding="utf-8"))


jautajumi = ielade_jautajumus()
print(f"Ielādēti {len(jautajumi)} jautājumi.")