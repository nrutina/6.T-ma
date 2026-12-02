def saglaba(vards, punkti, fails="66_highscore.csv"):
    with open(fails, "a", encoding="utf-8") as f:
        f.write(f"{vards},{punkti}\n")


def paradi_top(fails="66_highscore.csv"):
    with open(fails, encoding="utf-8") as f:
        rezultati = [rinda.strip().split(",") for rinda in f if rinda.strip()]

    rezultati.sort(key=lambda x: int(x[1]), reverse=True)

    print("\n--- TOP 5 ---")
    for i, (v, p) in enumerate(rezultati[:5], 1):
        print(f"{i}. {v} - {p}")