# # Davlatlar degan lug'at yarating, lug'at ichida bir nechta davlatlar haqida ma'lumotlarni lug'at ko'rinishida saqlang. Har bir davlat haqida ma'lumotni konsolga chiqaring.
# davlatlar = {
#     "O'zbekiston": {
#         "poytaxt": "Toshkent",
#         "aholi": 34000000,
#         "maydon": 448978,
#         "rasmiy_til": "o'zbekcha"
#     },
#     "AQSh": {
#         "poytaxt": "Vashington, D.C.",
#         "aholi": 331000000,
#         "maydon": 9833520,
#         "rasmiy_til": "inglizcha"
#     },
#     "Yaponiya": {
#         "poytaxt": "Tokio",
#         "aholi": 126000000,
#         "maydon": 377975,
#         "rasmiy_til": "yaponcha"
#     },
#     "Germaniya": {
#         "poytaxt": "Berlin",
#         "aholi": 83000000,
#         "maydon": 357022,
#         "rasmiy_til": "nemischa"
#     }
# }
# for davlat, info in davlatlar.items():
#     print(f"{davlat} haqida ma'lumot:")
#     for kalit, qiymat in info.items():
#         print(f"  {kalit.capitalize()}: {qiymat}")
#     print()

# Yuqoridagi dasturga o'zgartirish kiriting: konsolga barcha davlatlarni emas, foydalanuvchi so'ragan davlat haqida ma'lumot bering. Agar davlat sizning lug'atingizda mavjud bo'lmasa, "Bizda bu davlat haqida ma'lumot yo'q" degan xabarni chiqaring.

davlatlar = {
    "O'zbekiston": {
        "poytaxt": "Toshkent",
        "aholi": 34000000,
        "maydon": 448978,
        "rasmiy_til": "o'zbekcha"
    },
    "AQSh": {
        "poytaxt": "Vashington, D.C.",
        "aholi": 331000000,
        "maydon": 9833520,
        "rasmiy_til": "inglizcha"
    },
    "Yaponiya": {
        "poytaxt": "Tokio",
        "aholi": 126000000,
        "maydon": 377975,
        "rasmiy_til": "yaponcha"
    },
    "Germaniya": {
        "poytaxt": "Berlin",
        "aholi": 83000000,
        "maydon": 357022,
        "rasmiy_til": "nemischa"
    }
}

davlat_nomi = input("Davlat nomini kiriting: ")
if davlat_nomi in davlatlar:
    info = davlatlar[davlat_nomi]
    print(f"{davlat_nomi} haqida ma'lumot:")
    for kalit, qiymat in info.items():
        print(f"  {kalit.capitalize()}: {qiymat}")
else:
    print("Bizda bu davlat haqida ma'lumot yo'q.")

    