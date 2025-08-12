import requests
import bs4


## Определяем список ключевых слов:
KEYWORDS = ['дизайн', 'фото', 'web', 'python']

## Код программы

response = requests.get('https://habr.com/ru/articles/')
# print(response.request.headers)
soup = bs4.BeautifulSoup(response.text, features='lxml')
# articles = soup.find_all('div', attrs={'class': 'tm-articles-list'})
articles = soup.find_all('article', class_='tm-articles-list__item')
# print(articles)

article_list = []

for article in articles:

    # Ссылка на статью
    link_elem = article.find('a', class_='tm-title__link')
    link = 'https://habr.com' + link_elem['href'] if link_elem else "Нет ссылки"

    # дата выпуска статьи
    date = article.find('time')['datetime'][:10]
    # print(date_element)

    # Заголовок статьи
    title_element = article.find('h2', class_='tm-title tm-title_h2')
    title = title_element.text.strip()
    # print(title)

    # открываем статью
    if link:
        article_page = requests.get(link)
        article_soup = bs4.BeautifulSoup(article_page.text, 'lxml')
        # print(response_article.text)

        # теги статьи (список)
        tags_elems = article.find_all('a', class_='tm-publication-hub__link')
        tags = [tag.text.strip() for tag in tags_elems]
        # print(tags)

        # текст статьи
        text = article_soup.find('div', class_='tm-article-body').text
        # print(text)
        # break
        # Проверяем, есть ли ключевые слова в тексте статьи или ее тегах
        found_keywords = []
        for keyword in KEYWORDS:
            keyword_lower = keyword.lower()
            if (keyword_lower in text.lower()
                    or any(keyword_lower in tag.lower() for tag in tags)):
                found_keywords.append(keyword)

    if found_keywords:
        article_info = {
            'date': date,
            'title': title,
            'link': link,
            'keywords': found_keywords
        }
        article_list.append(article_info)

## Вывод результатов
for article in article_list:
    print(f"Найдено совпадение по ключам: {', '.join(article['keywords'])}")
    print(f"Дата: {article['date']}")
    print(f"Статья: {article['title']}")
    print(f"Ссылка: {article['link']}")
    print("---")