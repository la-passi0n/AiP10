from PIL import Image
import os

holiday_cards = {
    "новый год": "new_year.jpg",
    "день рождения": "birthday.jpg",
    "8 марта": "womens_day.jpg",
    "23 февраля": "defenders_day.jpg",
    "день святого валентина": "valentines.jpg"
}

print("Доступные праздники:", ", ".join(holiday_cards.keys()))

while True:
    holiday = input("К какому празднику нужна открытка? ").strip().lower()

    if holiday in holiday_cards:
        card_file = holiday_cards[holiday]
        Image.open(card_file).show()
    else:
        print("Такой праздник не найден")

    if input("\nИскать еще открытку? (да/нет): ").lower() != 'да':
        break