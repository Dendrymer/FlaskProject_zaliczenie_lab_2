
PROJEKT: Strona internetowa bazy filmów (Flask + SQLite)

OPIS PROJEKTU  
Aplikacja jest prostą stroną WWW stworzoną we Flasku, która umożliwia przeglądanie, dodawanie oraz usuwanie filmów z lokalnej bazy danych SQLite.  
Interfejs użytkownika został przygotowany w HTML z użyciem Milligram CSS oraz Font Awesome.

FUNKCJONALNOŚCI

1. Strona główna (/)  
   - Wyświetla listę wszystkich filmów z bazy danych.  
   - Pozwala zaznaczyć wiele filmów i usunąć je jednocześnie.  
   - Ładuje dane z tabeli "movies" w pliku movies.db.  
   - Obsługuje metodę GET (wyświetlanie) oraz POST (usuwanie zaznaczonych filmów).

2. Strona dodawania filmu (/addMovie)  
   - Formularz HTML pozwalający dodać nowy film.  
   - Obsługuje metodę POST, zapisując dane do bazy SQLite.  
   - Po dodaniu filmu następuje przekierowanie na stronę główną.

STRUKTURA BAZY DANYCH  
Aplikacja zakłada istnienie tabeli:

CREATE TABLE movies (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    title TEXT NOT NULL,
    year INTEGER NOT NULL,
    actors TEXT NOT NULL
);

Plik bazy danych: movies.db

URUCHAMIANIE APLIKACJI

1. Zainstaluj wymagane biblioteki:
   pip install -r requirements.txt

2. Upewnij się, że plik movies.db znajduje się w katalogu projektu.

3. Uruchom aplikację:
   python main.py

4. Aplikacja domyślnie działa pod adresem:
   `http://127.0.0.1:5000/` [(127.0.0.1 in Bing)](https://www.bing.com/search?q="http%3A%2F%2F127.0.0.1%3A5000%2F")
 

UŻYTE TECHNOLOGIE  
- Python  
- Flask  
- SQLite3  
- HTML + CSS (Milligram, Normalize.css)  
- Font Awesome  

UWAGI  
- Usuwanie filmów działa poprzez zaznaczenie checkboxów i wysłanie formularza metodą POST.  
- Dodawanie filmów odbywa się poprzez formularz na stronie /addMovie.  
- Aplikacja nie używa ORM — operacje wykonywane są bezpośrednio na SQLite.  
