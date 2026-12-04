from main import BooksCollector

# класс TestBooksCollector объединяет набор тестов, которыми мы покрываем наше приложение BooksCollector
# обязательно указывать префикс Test


class TestBooksCollector:

    # пример теста:
    # обязательно указывать префикс test_
    # дальше идет название метода, который тестируем add_new_book_
    # затем, что тестируем add_two_books - добавление двух книг
    def test_add_new_book_add_two_books(self):
        # создаем экземпляр (объект) класса BooksCollector
        collector = BooksCollector()

        # добавляем две книги
        collector.add_new_book('Гордость и предубеждение и зомби')
        collector.add_new_book('Что делать, если ваш кот хочет вас убить')

        # проверяем, что добавилось именно две
        # словарь books_rating, который нам возвращает метод get_books_rating, имеет длину 2
        assert len(collector.get_books_rating()) == 2

    # напиши свои тесты ниже
    # чтобы тесты были независимыми в каждом из них создавай отдельный экземпляр класса BooksCollector()
    def test_add_new_book_add_existing_book(self, collector):
        collector.add_new_book('Книга')
        collector.add_new_book('Книга')

        assert len(collector.get_books_genre()) == 1

    def test_set_book_genre_add_genre_for_existing_book(self, collector):

        collector.add_new_book('Книга')
        collector.set_book_genre('Книга', 'Фантастика')

        assert collector.get_book_genre('Книга') == 'Фантастика'

    def test_set_book_genre_add_genre_unknown_ganre(self, collector):
        collector.add_new_book('Книга')
        collector.set_book_genre('Книга', 'Жанр')

        assert collector.get_book_genre('Книга') == ''

    def test_get_book_genre_detective(self, collector):
        collector.add_new_book('Книга1')
        collector.set_book_genre('Книга1', 'Детективы')
        collector.add_new_book('Книга2')
        collector.set_book_genre('Книга2', 'Детективы')

        assert len(collector.get_books_with_specific_genre('Детективы')) == 2

    def test_get_books_with_specific_genre_with_comedy(self, collector):

        collector.add_new_book('Книга1')
        collector.set_book_genre('Книга1', 'Комедии')
        collector.add_new_book('Книга2')
        collector.set_book_genre('Книга2', 'Комедии')
        collector.add_new_book('Книга3')
        collector.set_book_genre('Книга3', 'Фантастика')

        res = collector.get_books_with_specific_genre('Комедии')

        assert len(res) == 2 and res[0] == 'Книга1'

    def test_get_books_genre(self, collector):
        collector.add_new_book('Книга1')
        collector.set_book_genre('Книга1', 'Детективы')

        assert collector.get_books_genre() == {'Книга1': 'Детективы'}

    def test_get_books_for_children_wihtout_ganre_age_rating(self, collector):

        collector.add_new_book('Книга2')
        collector.set_book_genre('Книга2', 'Комедии')
        collector.add_new_book('Книга3')
        collector.set_book_genre('Книга3', 'Фантастика')

        res = collector.get_books_for_children()

        assert res == ['Книга2', 'Книга3']

    def test_get_books_for_children_with_genre_horror_and_genre_detective(self, collector):
        collector.add_new_book('Книга1')
        collector.set_book_genre('Книга1', 'Детективы')
        collector.add_new_book('Книга2')
        collector.set_book_genre('Книга2', 'Ужасы')

        res = collector.get_books_for_children()

        assert res == []

    def test_add_book_in_favorites_for_existing_book(self, collector):

        collector.add_new_book('Книга1')
        collector.set_book_genre('Книга1', 'Комедии')
        collector.add_book_in_favorites('Книга1')

        assert collector.get_list_of_favorites_books() == ['Книга1']

    def test_delete_book_from_favorites_for_existing_book(self, collector):

        collector.add_new_book('Книга1')
        collector.set_book_genre('Книга1', 'Комедии')
        collector.add_book_in_favorites('Книга1')
        collector.delete_book_from_favorites('Книга1')

        assert collector.get_list_of_favorites_books() == []
