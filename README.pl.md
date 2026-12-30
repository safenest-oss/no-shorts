# No Shorts

Polski | [English](README.md)

Malutkie rozszerzenie do Chrome (Manifest V3), które usuwa YouTube Shorts. Część [SafeNest](https://github.com/safenest-oss), zbioru małych narzędzi open source, które czynią Internet bezpieczniejszym dla dzieci.

## Co robi

- Ukrywa Shorts na stronie głównej, w subskrypcjach, wynikach wyszukiwania i rekomendacjach
- Usuwa wpis „Shorts" z menu bocznego, także zwiniętego
- Ukrywa zakładkę „Shorts" na kanałach oraz filtr „Shorts"
- Przekierowuje linki `youtube.com/shorts/<ID>` do zwykłego odtwarzacza (`/watch?v=<ID>`)
- Adres `youtube.com/shorts/` bez ID przenosi na stronę główną, więc YouTube nie wybierze za Ciebie żadnego Shorta

Bez śledzenia, bez zapytań sieciowych, bez specjalnych uprawnień. Rozszerzenie działa tylko na `youtube.com`.

**Działa na komputerze, nie na telefonie.** Chrome na Androidzie i iPhonie nie obsługuje rozszerzeń. Na telefon zobacz [Jak ograniczyć Shorts na telefonie](docs/youtube-shorts-limit.pl.md).

## Instalacja

**Najprościej:** zainstaluj ze [sklepu Chrome](https://chromewebstore.google.com/detail/no-shorts/mdfcjmongbnjhgmaigbeohlkekepkohp) i kliknij **Dodaj do Chrome**. Rozszerzenie przetestowaliśmy tylko w Google Chrome na komputerze. Edge, Brave i Opera mają ten sam silnik, więc może działać i tam, ale tego nie sprawdziliśmy.

Wolisz zainstalować ręcznie (np. ze źródeł)? Zajmuje to około minuty, opis poniżej.

### 1. Pobierz pliki

- **Najprościej (bez wiedzy technicznej):** pobierz plik `no-shorts-vX.Y.Z.zip` z [najnowszego wydania](https://github.com/safenest-oss/no-shorts/releases/latest), rozpakuj go i otwórz `START-TUTAJ.html` (po polsku) albo `START-HERE.html` (po angielsku), w których jest przewodnik krok po kroku. Folder `no-shorts` w środku to samo rozszerzenie.
- **Ze źródeł:** kliknij zielony przycisk **Code**, potem **Download ZIP**, albo użyj `git clone https://github.com/safenest-oss/no-shorts.git`

### 2. Wczytaj do Chrome

1. Otwórz nową kartę i wpisz `chrome://extensions`
2. Włącz **Tryb programisty** (przełącznik w prawym górnym rogu)
3. Kliknij **Załaduj rozpakowane**
4. Wskaż folder, w którym jest plik `manifest.json` (w paczce wydania to `no-shorts`), i zatwierdź
5. „No Shorts" pojawi się na liście rozszerzeń. Możesz je przypiąć ikoną puzzla na pasku narzędzi

> Po ponownym uruchomieniu przeglądarki Chrome może wyświetlić komunikat o wyłączeniu rozszerzeń trybu programisty. Wybierz zachowanie rozszerzenia. Przy instalacji ze sklepu Chrome ten komunikat się nie pojawia.

### 3. Aktualizacja

Pobierz nową wersję, podmień zawartość folderu i kliknij ikonę odświeżania na karcie rozszerzenia w `chrome://extensions`.

### Instalacja dla dziecka (rodzice)

**Ręczna instalacja nie działa na profilu Chrome nadzorowanym przez Google Family Link.** W naszym teście Tryb programisty jest tam zablokowany, a profile nadzorowane mogą dodawać rozszerzenia tylko ze sklepu Chrome. Na profil dziecka zainstaluj ze [sklepu Chrome](https://chromewebstore.google.com/detail/no-shorts/mdfcjmongbnjhgmaigbeohlkekepkohp). Przetestowane na profilach nadzorowanych: dziecko klika **Poproś rodzica**, a Ty zatwierdzasz hasłem. Ustawienie Family Link **Rozszerzenia** (Ustawienia → Google Chrome i internet → Ustawienia zaawansowane) zostaw wyłączone, bo inaczej dziecko doda rozszerzenia bez pytania. **Ograniczenie:** dziecko na profilu nadzorowanym może nadal usunąć lub wyłączyć rozszerzenie bez hasła, bo Google nie wymaga zgody rodzica na usunięcie. Ponowne dodanie wymaga wtedy Twojej zgody. Pomysły na zablokowanie tego są w [zgłoszeniach](../../issues).

**Na telefonie** (w aplikacji YouTube i Chrome mobilnym nie ma rozszerzeń) użyj limitu Shorts w Family Link: zobacz [Jak ograniczyć Shorts na telefonie](docs/youtube-shorts-limit.pl.md).

Zwykłe rozszerzenie może też wyłączyć dziecko, które ma pełną kontrolę nad profilem, więc najlepiej działa razem z nadzorem i rozmową o tym, po co z niego korzystacie.

## Safari na Macu (ręcznie, tymczasowo)

Wydania nowsze niż v1.0.3 zawierają plik `no-shorts-safari-vX.Y.Z.zip`. Pobierz go z [najnowszego wydania](https://github.com/safenest-oss/no-shorts/releases/latest), rozpakuj i otwórz `START-TUTAJ.html`.

**To nie jest stała ochrona:** Safari usuwa ręcznie dodane rozszerzenie po pewnym czasie (w naszym teście przetrwało zamknięcie Safari, ale po dwóch dniach go nie było). Potrzebne jest nowe Safari na Macu (nie działa na iPhonie ani iPadzie). Do codziennego użytku wybierz wersję ze sklepu Chrome.

## Jak sprawdzić, że działa

Otwórz [youtube.com](https://www.youtube.com) i sprawdź:

| Co sprawdzić | Oczekiwany efekt |
|---|---|
| Strona główna | Brak półki „Shorts" między filmami |
| Menu po lewej | Brak wpisu „Shorts" |
| Wyszukanie popularnego tematu | Wyniki zawierają tylko zwykłe filmy, bez rzędu Shorts |
| Otwarcie kanału i spojrzenie na zakładki | Brak zakładki „Shorts" |
| Wklejenie w pasek adresu linku `youtube.com/shorts/<ID>` | Otwiera się jako zwykły film (`/watch?v=<ID>`) |
| Otwarcie `youtube.com/shorts/` bez ID | Trafiasz na stronę główną YouTube |

Dla porównania wyłącz rozszerzenie przełącznikiem w `chrome://extensions` i odśwież YouTube: Shorts wrócą. Włącz je ponownie, żeby znów je blokować.

Jeśli jakiś Short się przebije, zobacz sekcję poniżej.

## Znane ograniczenia

YouTube regularnie zmienia kod strony, więc część selektorów może z czasem przestać działać. Jeśli coś się przebije, [zgłoś problem](../../issues/new/choose) z adresem strony i, jeśli potrafisz, nazwą elementu z narzędzi deweloperskich (DevTools).

Rozszerzenie działa w przeglądarkach na komputerze. Nie wpływa na aplikację YouTube na telefonie, a mobilna wersja strony (`m.youtube.com`) nie jest w pełni obsługiwana ([#25](https://github.com/safenest-oss/no-shorts/issues/25)).

## Prywatność

Rozszerzenie nie zbiera żadnych danych. Zobacz [politykę prywatności](PRIVACY.md) (po angielsku).

## Licencja

[MIT](LICENSE)
