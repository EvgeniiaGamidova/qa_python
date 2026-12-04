import pytest

from main import BooksCollector


@pytest.fixture
def collector():

    collector = BooksCollector()

    return collector


@pytest.fixture
def add_book(name):
    collector.add_new_book(name)
