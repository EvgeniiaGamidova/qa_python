import pytest

from main import BooksCollector

data_books_genre = {'Книга1': 'Фантастика', 'Книга2': 'Ужасы',
                    'Книга3': 'Детективы', 'Книга4': 'Мультфильмы', 'Книга5': 'Комедии'}


@pytest.fixture
def collector():

    collector = BooksCollector()

    return collector


@pytest.fixture
def add_book(name):
    collector.add_new_book(name)
