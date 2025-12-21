import requests
from bs4 import BeautifulSoup
import json

def main():
    url = "https://mgkct.minskedu.gov.by/%D0%BE-%D0%BA%D0%BE%D0%BB%D0%BB%D0%B5%D0%B4%D0%B6%D0%B5/%D0%BF%D0%B5%D0%B4%D0%B0%D0%B3%D0%BE%D0%B3%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9-%D0%BA%D0%BE%D0%BB%D0%BB%D0%B5%D0%BA%D1%82%D0%B8%D0%B2"

    try:
        response = requests.get(url, timeout=10)
        response.raise_for_status()
        response.encoding = 'utf-8'
    except Exception as e:
        print(f"Ошибка при получении данных: {e}")
        return

    soup = BeautifulSoup(response.text, "html.parser")
    teacher_cards = soup.find_all("div", class_="item item_card")
    
    teachers_data = []

    for card in teacher_cards:
        name_tag = card.find("h3")
        name = name_tag.get_text(strip=True) if name_tag else "Неизвестно"

        post_tag = card.find("li", class_="tss")
        if post_tag:
            post = post_tag.get_text(strip=True).replace("Должность:", "").strip()
        else:
            post = "Не указана"

        teachers_data.append({
            "teacher": name,
            "post": post
        })

    with open("data.json", "w", encoding="utf-8") as f:
        json.dump(teachers_data, f, ensure_ascii=False, indent=4)

    print(f"Данные успешно сохранены в data.json. Записей: {len(teachers_data)}")

if __name__ == "__main__":
    main()
