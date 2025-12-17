import json
import os

def main():
    print("=== Задание 4: Генерация HTML-страницы из data.json ===")

    if not os.path.exists("data.json"):
        print("Файл data.json не найден.")
        return

    with open("data.json", "r", encoding="utf-8") as f:
        teachers = json.load(f)

    html = '''<!DOCTYPE html>
<html lang="ru">
<head>
    <meta charset="UTF-8">
    <title>Преподаватели МГКЦТ</title>
    <meta name="viewport" content="width=device-width, initial-scale=1">
    <style>
        * {
            box-sizing: border-box;
        }
        body {
            margin: 0;
            padding: 0;
            font-family: "Segoe UI", Roboto, Arial, sans-serif;
            background: linear-gradient(120deg, #0f2027, #203a43, #2c5364);
            color: #eaeaea;
        }
        .container {
            max-width: 1000px;
            margin: 40px auto;
            background-color: #1e2a38;
            padding: 30px 35px;
            border-radius: 14px;
            box-shadow: 0 10px 30px rgba(0, 0, 0, 0.4);
        }
        h1 {
            text-align: center;
            margin-bottom: 35px;
            font-size: 2.2em;
            color: #64b5f6;
            letter-spacing: 1px;
        }
        table {
            width: 100%;
            border-collapse: collapse;
            overflow: hidden;
            border-radius: 10px;
        }
        thead {
            background: linear-gradient(to right, #1976d2, #42a5f5);
        }
        th {
            padding: 14px 16px;
            text-align: left;
            color: #ffffff;
            font-size: 1em;
        }
        td {
            padding: 13px 16px;
            border-bottom: 1px solid #2f3f52;
            color: #e0e0e0;
        }
        tbody tr:nth-child(even) {
            background-color: #243447;
        }
        tbody tr:hover {
            background-color: #2f4b66;
            transition: background-color 0.2s ease-in-out;
        }
        td:first-child {
            text-align: center;
            font-weight: bold;
            color: #90caf9;
        }
        .footer {
            margin-top: 35px;
            text-align: center;
            font-size: 0.95em;
            color: #b0bec5;
        }
        .footer a {
            color: #64b5f6;
            text-decoration: none;
            font-weight: 500;
        }
        .footer a:hover {
            text-decoration: underline;
        }
    </style>
</head>
<body>
    <div class="container">
        <h1>Педагогический коллектив МГКЦТ</h1>
        <table>
            <thead>
                <tr>
                    <th>№</th>
                    <th>ФИО преподавателя</th>
                    <th>Должность</th>
                </tr>
            </thead>
            <tbody>
'''

    for i, teacher in enumerate(teachers, 1):
        html += f'''                <tr>
                    <td>{i}</td>
                    <td>{teacher["name"]}</td>
                    <td>{teacher["post"]}</td>
                </tr>\n'''

    html += '''            </tbody>
        </table>
        <div class="footer">
            Данные взяты с официального сайта: 
            <a href="https://mgkct.minskedu.gov.by/о-колледже/педагогический-коллектив" target="_blank">
                Педагогический коллектив — МГКЦТ
            </a>
        </div>
    </div>
</body>
</html>'''

    with open("index.html", "w", encoding="utf-8") as f:
        f.write(html)

    print("Файл index.html успешно создан!")

if __name__ == "__main__":
    main()