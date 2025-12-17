import requests
from bs4 import BeautifulSoup
import json
import os

def main():
    print("=== Задание 3: Сохранение данных в data.json ===")
    url = "https://mgkct.minskedu.gov.by/о-колледже/педагогический-коллектив"

    try:
        response = requests.get(url, timeout=10)
        response.raise_for_status()
        response.encoding = 'utf-8'
    except requests.RequestException as e:
        print(f"Ошибка при загрузке страницы: {e}")
        return

    soup = BeautifulSoup(response.text, "html.parser")
    teacher_cards = soup.find_all("div", class_="item item_card")

    teachers = []
    for card in teacher_cards:
        name_elem = card.find("h3")
        name = name_elem.get_text(strip=True) if name_elem else "Не указано"

        post_elem = card.find("li", class_="tss")
        if post_elem:
            post_text = post_elem.get_text(strip=True)
            if post_text.startswith("Должность: "):
                post = post_text[len("Должность: "):]
            else:
                post = post_text
        else:
            post = "Не указана"

        teachers.append({"name": name, "post": post})

    with open("data.json", "w", encoding="utf-8") as f:
        json.dump(teachers, f, ensure_ascii=False, indent=4)

    print(f"Успешно сохранено {len(teachers)} преподавателей в файл data.json")

if __name__ == "__main__":
    main()