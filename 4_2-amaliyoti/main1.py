# Python izohli lug'atini yarating va lug'atga kamida 10 ta so'z qo'shing. Lug'atdagi har bir kalit va qiymatni for tsikli yordamida, alifbo ketma-ketligida chiroyli qilib konsolga chiqaring.

# alphabet = ['z', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'a']
# a = alphabet.sort()
# print(a)

# Davlatlar va ularning poytaxtlari lug'atini tuzing. Avval lug'atdagi davlatlarni, keyin poytaxtlarni alohida-alohida, alifbo ketma-ketligida konsolga chiqaring.
# countries_capitals = {
#     'O‘zbekiston': 'Toshkent',  
#     'AQSh': 'Vashington',
#     'Rossiya': 'Moskva',
#     'Xitoy': 'Pekin',
#     'Hindiston': 'Nyu-Dehli',
#     'Fransiya': 'Parij',
#     'Germaniya': 'Berlin',
#     'Italiya': 'Rim',
#     'Yaponiya': 'Tokio',
#     'Kanada': 'Ottava'
# }
# print("Davlatlar:")
# for country in sorted(countries_capitals.keys()):
#     print(country)

# print("\nPoytaxtlar:")
# for capital in sorted(countries_capitals.values()):
#     print(capital)

# Foydalanuvchidan istalgan davlatni kiritishni so'rang va shu davlatning poytaxtini konsolga chiqaring. Agar foydalanuvchi lug'atda yo'q davlatni kiritsa, "Bizda bunday ma'lumot yo'q" degan xabarni chiqaring.

# countries_capitals = {
#     'O‘zbekiston': 'Toshkent',  
#     'AQSh': 'Vashington',
#     'Rossiya': 'Moskva',
#     'Xitoy': 'Pekin',
#     'Hindiston': 'Nyu-Dehli',
#     'Fransiya': 'Parij',
#     'Germaniya': 'Berlin',
#     'Italiya': 'Rim',
#     'Yaponiya': 'Tokio',
#     'Kanada': 'Ottava'
# }

# countryInput = input('Davlat kiriting:')
# pyDaLugatOne = countries_capitals.get(countryInput, 'Bunday Davlat poytaxti yo`q')
# print(pyDaLugatOne)


# Restoran menusi lug'atini tuzing (kamida 10 ta taom-narh juftligini kiriting). Foydalanuvchidan 3 ta ovqat buyurtma berishni so'rang. Foydalanuvchi kiritgan taomlarni menu bilan solishtiring, agar taom menuda bo'lsa narhini ko'rsating, aks holda "bizda bunday taom yo'q" degan xabarni chiqaring.

restaurant_menu = {
    'osh':12000,
    'lag\'mon':15000,
    'shashlik':25000,
    'manti':20000,
    'somsa':8000,   
    'chuchvara':18000,
    'shorva':10000,
    'kabob':22000,
    'qozon kabob':30000,
    'halva':7000
}

for i in range(3):
    savol = str(input("Nima yemoqchisiz"))
    if savol in restaurant_menu:
        print(restaurant_menu.get(savol, "bizda bunday taom yo'q"))
    else:
        print("bizda bunday taom yo'q")