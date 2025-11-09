import requests
from bs4 import BeautifulSoup
from time import sleep


def get_book_data(url: str) -> dict:
    """
    Получает данные о книге с одной страницы Books to Scrape.
    """
    response = requests.get(url)
    response.raise_for_status()
    soup = BeautifulSoup(response.text, "html.parser")

    # Название
    title = soup.select_one(".product_main h1").text.strip()

    # Цена
    price = soup.select_one(".price_color").text.strip()

    # Рейтинг
    rating_tag = soup.select_one(".star-rating")
    rating = rating_tag["class"][1] if rating_tag else None

    # Количество в наличии
    availability = soup.select_one(".availability").text.strip()

    # Описание
    desc_tag = soup.select_one("#product_description")
    description = desc_tag.find_next("p").text.strip() if desc_tag else None

    # Таблица характеристик (Product Information)
    table = soup.select_one("table.table.table-striped")
    product_info = {}
    if table:
        for row in table.select("tr"):
            key = row.th.text.strip()
            value = row.td.text.strip()
            product_info[key] = value

    return {
        "title": title,
        "price": price,
        "rating": rating,
        "availability": availability,
        "description": description,
        "product_info": product_info,
    }


def scrape_books(save_to_file: bool = False) -> list:
    """
    Собирает данные обо всех книгах на сайте Books to Scrape.
    """
    base_url = "http://books.toscrape.com/catalogue/page-{}.html"
    all_books = []

    for page_num in range(1, 3):  # 50 страниц каталога
        url = base_url.format(page_num)
        response = requests.get(url)
        if response.status_code != 200:
            break

        soup = BeautifulSoup(response.text, "html.parser")
        book_links = soup.select("article.product_pod h3 a")

        for link in book_links:
            relative_url = link.get("href")
            book_url = "http://books.toscrape.com/catalogue/" + relative_url.replace(
                "../", ""
            )
            try:
                data = get_book_data(book_url)
                all_books.append(data)
            except Exception as e:
                print(f"Ошибка при обработке {book_url}: {e}")
            sleep(0.3)

    if save_to_file:
        with open("books_data.txt", "w", encoding="utf-8") as f:
            for book in all_books:
                f.write(str(book) + "\n")

    return all_books
