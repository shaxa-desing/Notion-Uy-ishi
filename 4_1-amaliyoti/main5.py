# Masala 5

# juftson = int(input("Juft sonni kiriting"))

# if juftson % 2 == 0:
#     print("Raxmat")
# else:
#     print("Bu son juft ema")


# Masala 6


# yosh = int(input("Yoshinggizni kiriting"))

# if yosh == 4 or yosh > 60:
#     print("Chipta narxi siz uchun tekin!")
# elif yosh <= 18:
#     print("Siz uchun chipta narxi 10 000 so'm")
# elif yosh >= 19:
#     print("Siz uchun chipta narxi 20 000 so'm")

# Masala 7

# a, b = map(int, input("Ikkita son kiriting:").split(" "))
# if a ==b:
#     print(f"{a} son {b} songga teng ekan")
# elif a>b:
#     print(f"{a} son {b} sondan katta ekan")
# elif a<b:
#     print(f"{a} son {b} sondan kichik ekan")

# Masala 8 


# mahsulotlar = ['Olma', "Uzum", "Kivi", "Tuxum", "Karam", "Tuz", "Yog'", "Ananas", "Shirinliklar", "Sovun", "Kir yuvush uchun gel"]
# savat = []
# mijoz = str(input("Mahsulot nomini kiriting"))

# if mijoz in mahsulotlar:
#     print(f"Menuda {mijoz} bor")
# else:
#     print(f"Kechirasiz, do'konda {mijoz} yo'q")


# Masala 9

# mahsulotlar = ['Olma', "Uzum", "Kivi", "Tuxum", "Karam", "Tuz", "Yog'", "Ananas", "Shirinliklar", "Sovun", "Kir yuvush uchun gel"]
# bor_mahsulotlar = []
# yoq_mahsulotlar = []
# mijoz1, mijoz2, mijoz3, mijoz4, mijoz5 = map(str, input("Mahsulotlar nomini kiriting").split(" "))


# if mijoz1 in mahsulotlar:
#     bor_mahsulotlar.pop
#     if mijoz2 in mahsulotlar:
#         bor_mahsulotlar.pop
#         if mijoz3 in mahsulotlar:
#             bor_mahsulotlar.pop
#             if mijoz4 in mahsulotlar:
#                 bor_mahsulotlar.pop
#                 if mijoz5 in mahsulotlar:
#                      bor_mahsulotlar.pop
#     print(f"Sizning maxsulotlaringgiz {bor_mahsulotlar} ")
# else:
#     if yoq_mahsulotlar == []:
#         print(f"Sizning maxsulotlaringgiz topilmadi")
#     else:
#         print(f"Sizning maxsulotlaringgiz {yoq_mahsulotlar}")
    
# for mijoz in mahsulotlar:
#     if mijoz in mijoz1:
#         bor_mahsulotlar.append(mijoz1)
#     if mijoz in mijoz2:
#         bor_mahsulotlar.pop
#     if mijoz in mijoz3:
#         bor_mahsulotlar.pop
#     if mijoz in mijoz4:
#         bor_mahsulotlar.pop
#     if mijoz in mijoz5:
#         bor_mahsulotlar.pop
#     print(f"Sizning maxsulotlaringgiz {bor_mahsulotlar}")


# mahsulotlar = [
#     "olma", "banan", "non", "sut", "shakar",
#     "tuz", "yog'", "guruch", "choy", "qahva"
# ]

# bor_mahsulotlar = []
# mavjud_emas = []

# for i in range(5):
#     mahsulot = input(f"{i+1}-mahsulotni kiriting: ")
    
#     if mahsulot in mahsulotlar:
#         bor_mahsulotlar.append(mahsulot) # type: ignore
#     else:
#         mavjud_emas.append(mahsulot)  # type: ignore

# if not mavjud_emas:
#     print("Siz so‘ragan barcha mahsulotlar do‘konimizda bor")
# else:
#     print("Quyidagi mahsulotlar do‘konimizda yo‘q:")
#     print(mavjud_emas) # type: ignore


# Masala 10

foydalanuvchilar = ['ali', 'vali', 'hasan', 'husan', 'admin']
login = str(input("Yangi login tanlang: "))
if login in foydalanuvchilar:
    print("Login band, yangi login tanlang!")
else:
    print("Xush kelibsiz!")

# Masala 11
# son = int(input("Istalgan sonni kiriting: "))
# for n in range(2, 11):
#     if son % n == 0:
#         print(f"{son} soni {n} ga qoldiqsiz bo'linadi")
#     else:
#         print(f"{son} soni {n} ga qoldiqsiz bo'linmaydi")

# Masala 12



# Masala 13
