import requests
from bs4 import BeautifulSoup

def main():
    print("=== Задание 2: Парсинг преподавателей МГКЦТ ===")
    print("Загружаем данные с сайта...\n")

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

    if not teacher_cards:
        print("Не найдено ни одного преподавателя. Проверьте структуру HTML.")
        return

    print("Найденные преподаватели:\n")

    for i, card in enumerate(teacher_cards, 1):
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

        print(f"{i}. Teacher: {name}; Post: {post};")

if __name__ == "__main__":
    main()