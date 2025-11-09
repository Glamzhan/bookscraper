import pytest
from scraper import get_book_data, scrape_books


@pytest.fixture
def sample_book_url():
    """Пример URL для тестов."""
    return "http://books.toscrape.com/catalogue/a-light-in-the-attic_1000/index.html"


def test_get_book_data_returns_dict(sample_book_url):
    """Проверяем, что get_book_data возвращает словарь с нужными ключами."""
    data = get_book_data(sample_book_url)
    assert isinstance(data, dict)
    required_keys = {
        "title",
        "price",
        "rating",
        "availability",
        "description",
        "product_info",
    }
    assert required_keys.issubset(data.keys())


def test_get_book_data_title_correct(sample_book_url):
    """Проверяем, что заголовок книги совпадает с ожидаемым."""
    data = get_book_data(sample_book_url)
    assert data["title"] == "A Light in the Attic"


def test_scrape_books_collects_multiple_books():
    """Проверяем, что scrape_books собирает данные хотя бы о нескольких книгах."""
    books = scrape_books(save_to_file=False)
    assert isinstance(books, list)
    assert len(books) > 0
    assert all(isinstance(b, dict) for b in books)
