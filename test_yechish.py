savollar = [
    ("Python'da ro'yxat qaysi qavs bilan yoziladi?", "[]"),
    ("Funksiyani e'lon qilish kalit so'zi nima?", "def"),
    ("Matn uzunligini topuvchi funksiya qaysi?", "len")
]


def test_otkaz(savollar_royxati):
    ball = 0
    for savol, togri_javob in savollar_royxati:
        javob = input(f"{savol} ").strip()
        if javob == togri_javob:
            ball += 1
    return ball


if __name__ == "__main__":
    natija = test_otkaz(savollar)
    print(f"Natija: {natija}/{len(savollar)}")