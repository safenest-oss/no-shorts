# No Shorts w Safari: test na Macu

[English](safari-test.md) | Polski

To jest **test**, a nie gotowa wersja. Pierwszy test w Safari na Macu się udał (grudzień 2026: menu i wyszukiwarka bez Shorts). Konta dziecka i Czasu przed ekranem jeszcze nie sprawdziliśmy. Zgłoszenie z planem: [#26](https://github.com/safenest-oss/no-shorts/issues/26).

Tymczasowe rozszerzenie znika po pewnym czasie. W naszym teście przetrwało zamknięcie Safari, ale po dwóch dniach go nie było; zewnętrzne źródło podaje limit 24 godzin ([źródło](https://moderok.dev/blog/convert-chrome-extension-to-safari-web-extension/)), czego nie potwierdziliśmy. Nie nadaje się więc do stałej ochrony.

Nazwy w menu podajemy po polsku i po angielsku. Polskich nazw nie sprawdziliśmy, u Ciebie mogą brzmieć trochę inaczej.

**Wymagania:** potrzebne jest nowsze Safari z przyciskiem **Add Temporary Extension** (według [tego opisu](https://www.stefanvd.net/blog/2026/02/01/how-to-load-and-debug-safari-extensions-without-xcode/) pojawił się w Safari 26). W Safari 16.6 na macOS Big Sur w naszym teście nie dało się dodać lokalnego rozszerzenia. Na takim Macu użyj wersji ze [sklepu Chrome](https://chromewebstore.google.com/detail/no-shorts/mdfcjmongbnjhgmaigbeohlkekepkohp) w przeglądarce Chrome.

## 1. Pobierz pliki

1. Pobierz [ZIP z gałęzi `develop`](https://github.com/safenest-oss/no-shorts/archive/refs/heads/develop.zip).
2. Jeśli Safari nie rozpakuje go samo, kliknij plik dwa razy.
3. Zapamiętaj folder, w którym leży plik `manifest.json`.

## 2. Najpierw włącz narzędzia programistyczne

Bez tego kroku nie zobaczysz przycisku do dodania rozszerzenia.

1. Otwórz Safari → **Ustawienia** (Settings, ⌘ ,).
2. Przejdź do **Zaawansowane** (Advanced).
3. Zaznacz **Pokaż funkcje dla programistów** (Show features for web developers).

W oknie ustawień pojawi się nowa zakładka **Programistyczne** (Developer).

## 3. Dodaj rozszerzenie

1. W zakładce **Programistyczne** (Developer) zaznacz **Zezwalaj na niepodpisane rozszerzenia** (Allow unsigned extensions). Mac może poprosić o hasło.
2. Kliknij **Dodaj tymczasowe rozszerzenie** (Add Temporary Extension) i wskaż folder z `manifest.json`.
3. W zakładce **Rozszerzenia** (Extensions) włącz **No Shorts**.
4. Otwórz [youtube.com](https://www.youtube.com). Gdy Safari zapyta o dostęp (lub po kliknięciu ikony rozszerzenia obok paska adresu), wybierz **Always Allow on This Website** (zawsze zezwalaj na tej stronie).
5. Odśwież stronę.

**Do czasu tej zgody Shorts są nadal widoczne.** Nie wybieraj podświetlonego przycisku **Allow for One Day**, bo zgoda wygaśnie po jednym dniu. Opcja dla wszystkich stron (**Every Website**) nie jest potrzebna.

Safari ostrzega, że rozszerzenie może czytać i zmieniać stronę, w tym dane takie jak hasła. To opis tego, na co pozwala taki dostęp. No Shorts niczego nie zbiera ani nie wysyła ([prywatność](../PRIVACY.md)).

Nie widzisz którejś opcji? Zapisz wersję macOS i Safari oraz zrób zrzut ekranu. Na koncie dziecka opcje mogą być zablokowane, to też jest wynik testu.

Jeśli dziecko ma na Macu osobne konto, wykonaj test po zalogowaniu na to konto.

## 4. Czy działa

| Nr | Co sprawdzić | Oczekiwany efekt |
|---|---|---|
| T1 | Strona główna | Brak półki „Shorts” |
| T2 | Menu po lewej, szerokie i zwinięte | Brak wpisu „Shorts” |
| T3 | Wyszukanie popularnego tematu | Brak Shorts w wynikach |
| T4 | Dowolny kanał | Brak zakładki „Shorts” |
| T5 | Wklejony adres `youtube.com/shorts/<ID>` | Otwiera się jako zwykły film (`/watch?v=<ID>`) |
| T6 | Kilka minut klikania po YouTube bez odświeżania | Shorts nie wracają |
| T7 | Okno prywatne (po włączeniu rozszerzenia dla okien prywatnych w ustawieniach) | Jak T1 i T5 |

Dla porównania wyłącz No Shorts i odśwież stronę. Shorts powinny wrócić.

## 5. Czy dziecko może to wyłączyć

Ta część jest opcjonalna. Ma sens tylko wtedy, gdy dziecko ma na Macu skonfigurowane konto dziecka. Wykonaj ją na tym koncie, bez zamykania Safari:

| Nr | Co sprawdzić |
|---|---|
| S1 | Przed zmianami: czy da się wyłączyć No Shorts bez hasła? |
| S2 | W **Czasie przed ekranem** (Screen Time) włącz ograniczenia treści i ogranicz strony dla dorosłych. Czy przełącznik No Shorts jest teraz wyszarzony? |
| S3 | Czy No Shorts nadal działa po włączeniu ograniczeń? |
| S4 | Czy dziecko może cofnąć dostęp do YouTube w Safari → **Ustawienia** → **Witryny** (Websites), przed i po włączeniu ograniczeń? |

To tylko przypuszczenie, że ograniczenia blokują przełącznik ([notatka dostawcy innego rozszerzenia](https://support.1blocker.com/en/articles/9313634-extensions-are-greyed-out-in-settings)). Wersja z App Store może zachowywać się inaczej niż tymczasowa.

## 6. Posprzątaj po teście

Zwłaszcza na Macu dziecka:

1. Usuń lub wyłącz tymczasowe rozszerzenie.
2. Odznacz **Zezwalaj na niepodpisane rozszerzenia**.
3. Odznacz **Pokaż funkcje dla programistów**.
4. Przywróć poprzednie ustawienia Czasu przed ekranem.

## 7. Wyślij wynik

Skopiuj tabelę do komentarza w [#26](https://github.com/safenest-oss/no-shorts/issues/26), po jednej kolumnie na Maca. Zgłoszenie jest publiczne: nie podawaj imion dzieci i zamaż dane osobowe na zrzutach.

```
| Test | Mac A (rodzic) | Mac B (dziecko) | Mac C (dziecko) |
|---|---|---|---|
| macOS / Safari |  |  |  |
| Dodanie rozszerzenia |  |  |  |
| T1 strona główna |  |  |  |
| T2 menu |  |  |  |
| T3 wyszukiwanie |  |  |  |
| T4 kanał |  |  |  |
| T5 przekierowanie |  |  |  |
| T6 bez odświeżania |  |  |  |
| T7 okno prywatne |  |  |  |
| S1 wyłączenie bez hasła |  |  |  |
| S2 przełącznik wyszarzony |  |  |  |
| S3 działa z ograniczeniami |  |  |  |
| S4 cofnięcie dostępu |  |  |  |
```
