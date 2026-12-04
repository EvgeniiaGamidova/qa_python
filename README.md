# Тесты для класса BooksCollector

Набор автотестов на `pytest` для проверки функциональности приложения `BooksCollector`.

## Список проверок

* `test_add_new_book_add_existing_book` — запрет дубликатов книг
* `test_set_book_genre_add_genre_for_existing_book` — установка жанра книге
* `test_set_book_genre_add_genre_unknown_ganre` — игнорирование несуществующего жанра
* `test_get_book_genre_detective` — количество детективных книг
* `test_get_books_with_specific_genre_with_comedy` — фильтрация по комедиям
* `test_get_books_genre` — получение словаря жанров
* `test_get_books_for_children_wihtout_ganre_age_rating` — подходящие детям книги
* `test_get_books_for_children_with_genre_horror_and_genre_detective` — исключение взрослых жанров
* `test_add_book_in_favorites_for_existing_book` — добавление в избранное
* `test_delete_book_from_favorites_for_existing_book` — удаление из избранного
