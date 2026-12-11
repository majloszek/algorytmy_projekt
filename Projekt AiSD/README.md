# Aplikacja okienkowa o strukturach danych 

## Projekt zawiera:
1.**Implementacje węzła `Node`**

# Aplikacja okienkowa o strukturach danych 

## Projekt zawiera:
1.**Implementacje węzła `Node`**

### Struktury:
2. **`SinglyLinkedList`** - lista jednokierunkowa
3. **`DoublyLinkedList`** - lista dwukierunkowa 
4. **`CircularSinglyLinkedList`** - cykliczna lista jednokierunkowa
5. **`CircularDoublyLinkedList`** - cykliczna lista dwukierunkowa 
6. **`QueueFIFO`** - kolejka FIFO (First-In, First-Out)
7. **`StackLIFO`** - stos LIFO (Last-In, First-Out)

## Wymagania:
**System operacyjny**: Windows 10/11 (do uruchomienia wersji `.exe`) lub dowolny system z obsługą GUI do uruchomienia projektu ze źródła.

**Python**: wersja 3.10 lub nowsza - ze względu na użycie `Node | None`.

**Biblioteki**: nie wymaga instalowania dodatkowych bibliotek do uruchomienia.

**Wersja pythona użyta przy robieniu projektu** : `3.14.5`.

## Uruchomienie:
**Za pomocą pliku `.exe`:**
W folderze ProjektAiSD znajduje się folder o nazwie dist. W nim jest plik `StrukturyDanych.exe`. Jego dwukrotne kliknięcie spowoduje uruchomienie aplikacji.

**Za pomocą terminala:**
W terminalu należy otworzyć główny katalog projektu, następnie uruchomić program za pomocą komendy `python ProjektAiSD.py` lub `py ProjektAiSD.py`

**Za pomocą IDE:**
Po pobraniu folderu z projektem można uruchomić program za pomocą programu `IDE` (np. `PyCharm`, `Visual Studio`) przy użyciu opcji `Run ProjektAiSD`.

## Użycie AI:
Do wykonania aplikacji okienkowej (za pomocą biblioteki tkinter) zostało w całości wykorzystane AI.

## Przeprowadzone testy(opis trzech):

1. **Test pustej struktury i pojedynczego węzła:**
Na pustej instancji(brak wartości) każdej listy wywołano `remove_from_beginning()`, `remove_from_end()`, `remove_value(7)`, `find(7)`. Dodano i usunięto wartość `7`.
Miało to na celu sprawdzić czy program poprawnie pokaże wartość `None` oraz `rozmiar 0`.

2. **Test duplikatów:**
Usunięta musi zostać zawsze pierwsza(od strony heada) wartość niezależnie ile razy się powtarza.
W celu testu stworzono listę `[7, 6, 7, 3]`. Wynikiem jest `[6, 7, 3]` co znaczy że wszystko działa poprawnie.

3. **Test kolejności w FIFO i LIFO:**
Aby sprawdzić czy struktury działają poprawnie dodano kolejno wartości `7, 10, 2` (3 wartości) i potem wykonano cztery pobrania(`dequeue`/`pop`).
Jeżeli program działa poprawnie w FIFO powinien zwrócić `[7, 10, 2, None]` a w LIFO `[2, 10, 7, None]`.
Poprawność działania sprawdza również assert(jeżeli kolejność podana przez program nie zgadza się z tą ręcznie wpisaną w assercie, użytkownikowi pokazuje się błąd).

## Autor:

Miłosz Osiński `IO gr. 2`
