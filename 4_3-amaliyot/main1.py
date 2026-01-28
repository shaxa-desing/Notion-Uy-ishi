#Adabiyot (ilm-fan, san'at, internet) olamidagi 4 ta mashxur shaxlar haqidagi ma'lumotlarni lug'at ko'rinishida saqlang. Lug'atlarni bitta ro'yxatga joylang, va har bir shaxs haqidagi ma'lumotni konsolga chiqaring.

shaxs1 = { # type: ignore
    "ism": "Albert Einstein",
    "kasb": "Fizik",
    "mashhur_asar": "Nisbiylik nazariyasi",
    "yosh": 76
}

shaxs2 = { # type: ignore
    "ism": "Leonardo da Vinci",
    "kasb": "Rassom va ixtirochi",
    "mashhur_asar": "Mona Liza",
    "yosh": 67
}

shaxs3 = { # type: ignore
    "ism": "Marie Curie",
    "kasb": "Kimyogar va fizik",
    "mashhur_asar": "Radioaktivlik tadqiqotlari",
    "yosh": 66
}

shaxs4 = { # type: ignore
    "ism": "Tim Berners-Lee",
    "kasb": "Kompyuter olimi",
    "mashhur_asar": "World Wide Web",
    "yosh": 67
}

shaxslar = [shaxs1, shaxs2, shaxs3, shaxs4]

for shaxs in shaxslar:
    print(f"{shaxs['ism']} "
          f"{shaxs['kasb']} "
          f"{shaxs['yosh']} "
          f"{shaxs['mashhur_asar']}")
    