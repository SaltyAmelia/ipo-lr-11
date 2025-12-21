import json

def main():
    try:
        with open('data.json', 'r', encoding='utf-8') as f:
            teachers = json.load(f)
    except FileNotFoundError:
        print("Ошибка: Файл data.json не найден!")
        return

    html = '''<!DOCTYPE html>
<html lang="ru">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Преподаватели МГКЦТ</title>
    <style>
        body {
            font-family: 'Segoe UI', sans-serif;
            background: linear-gradient(135deg, #1e3c72 0%, #2a5298 100%);
            color: #fff;
            margin: 0;
            padding: 40px;
            display: flex;
            flex-direction: column;
            align-items: center;
        }
        .container {
            background: #ffffff;
            color: #333;
            padding: 25px;
            border-radius: 12px;
            box-shadow: 0 10px 30px rgba(0,0,0,0.5);
            width: 100%;
            max-width: 800px;
        }
        h1 { margin-bottom: 20px; text-align: center; color: #fff; }
        table { width: 100%; border-collapse: collapse; margin-top: 10px; }
        th { background: #2a5298; color: #fff; padding: 12px; text-align: left; }
        td { padding: 12px; border-bottom: 1px solid #eee; }
        tr:hover { background: #f1f4f9; }
        .footer { margin-top: 25px; text-align: center; }
        .footer a { color: #fff; text-decoration: underline; }
    </style>
</head>
<body>
    <h1>Педагогический коллектив МГКЦТ</h1>
    <div class="container">
        <table>
            <thead>
                <tr>
                    <th>№</th>
                    <th>Преподаватель</th>
                    <th>Должность</th>
                </tr>
            </thead>
            <tbody>
'''

    for i, t in enumerate(teachers, 1):
        html += f'''                <tr>
                    <td>{i}</td>
                    <td>{t["teacher"]}</td>
                    <td>{t["post"]}</td>
                </tr>\n'''

    html += f'''            </tbody>
        </table>
    </div>
    <div class="footer">
        <a href="https://mgkct.minskedu.gov.by/" target="_blank">Официальный сайт МГКЦТ</a>
    </div>
</body>
</html>'''

    with open("index.html", "w", encoding="utf-8") as f:
        f.write(html)
    print("Страница index.html готова!")

if __name__ == "__main__":
    main()
