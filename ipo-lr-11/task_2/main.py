import requests
from bs4 import BeautifulSoup

def main():
    print("=== Парсинг преподавателей МГКЦТ ===")
    url = "https://mgkct.minskedu.gov.by/%D0%BE-%D0%BA%D0%BE%D0%BB%D0%BB%D0%B5%D0%B4%D0%B6%D0%B5/%D0%BF%D0%B5%D0%B4%D0%B0%D0%B3%D0%BE%D0%B3%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B9-%D0%BA%D0%BE%D0%BB%D0%BB%D0%B5%D0%BA%D1%82%D0%B8%D0%B2"
    
    try:
        response = requests.get(url, timeout=10)
        response.raise_for_status()
        response.encoding = 'utf-8'
    except requests.RequestException as e:
        print(f"Ошибка: {e}")
        return

    soup = BeautifulSoup(response.text, "html.parser")
    teacher_cards = soup.find_all("div", class_="item item_card")

    if not teacher_cards:
        print("Данные не найдены")
        return

    for i, card in enumerate(teacher_cards, 1):
        name_tag = card.find("h3")
        name = name_tag.get_text(strip=True) if name_tag else "Не указано"

        post_tag = card.find("li", class_="tss")
        if post_tag:
            post = post_tag.get_text(strip=True).replace("Должность:", "").strip()
        else:
            post = "Не указана"

        print(f"{i}. Teacher: {name}; Post: {post};")

if __name__ == "__main__":
    main()
