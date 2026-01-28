# Oila a'zolaringiz (do'stlaringiz) dan 3 ta sevimli kino-seriali haqida so'rang. Do'stingiz ismi kalit, uning sevimli kinolarini esa ro'yxat ko'rinishida lug'artga saqlang. Natijani konsolga chiqaring.

kino_serial = {
    'ali': ['Inception', 'Interstellar', 'The Dark Knight'],
    'vali': ['Breaking Bad', 'Game of Thrones', 'Stranger Things'],
    'hasan': ['The Matrix', 'John Wick', 'Speed']
}
for ism, kinolar in kino_serial.items():
    print(f"{ism.title()}ning sevimli kino-serialari:")
    for kino in kinolar:
        print(f"- {kino}")
    print()