# Vokabeltrainer

Vier Vokabeltrainer mit Karteikasten und Hörmodus. Alle sind über die Startseite
https://wolfgangmockel-del.github.io/vokabeltrainer-/ erreichbar (großer Button „Alltag 300“, darunter das Menü),
und in jedem Trainer führt „☰ Menü“ zu den anderen:

| App | Adresse | Inhalt |
|---|---|---|
| Englisch | https://wolfgangmockel-del.github.io/vokabeltrainer-/englisch/ | Grundwortschatz 2000 (1796 Einträge) |
| Kroatisch | https://wolfgangmockel-del.github.io/vokabeltrainer-/kroatisch/ | 1200 Vokabeln und 300 Redewendungen (A2) |
| Spanisch | https://wolfgangmockel-del.github.io/vokabeltrainer-/spanisch/ | 1200 Vokabeln und 300 Redewendungen (A2) |
| Kfz-Gutachter | https://wolfgangmockel-del.github.io/vokabeltrainer-/kfz/ | 57 Lernkarten, 46 Quizfragen und zufällige Schadensfälle zu Schadensklassen, WBW, WBA, Restwert, Reparaturaufwand, Wertminderung |
| Alltag 300 | https://wolfgangmockel-del.github.io/vokabeltrainer-/alltag/ | 300 Alltagswörter und -sätze nach Themen, Englisch, Kroatisch, Spanisch oder alle drei auf einmal |

Auf Android die Startseite in Chrome öffnen und im Chrome-Menü „App installieren“ bzw. „Zum Startbildschirm hinzufügen“ wählen.
Dann sind alle vier Trainer in einer App.
Jede App hat ihren eigenen Lernstand, pro Person, auf dem jeweiligen Handy.

Für Kroatisch und Spanisch braucht das Handy die passende Stimme der Google Sprachausgabe
(Einstellungen → System → Sprache & Eingabe → Sprachausgabe → Sprachdaten installieren).

## Ändern

Die Vokabeln stehen in `vokabeln.csv`, `vokabeln-hr.csv`, `vokabeln-es.csv` und `vokabeln-alltag.csv`
(Deutsch;Englisch;Kroatisch;Spanisch;Thema), der App-Code in `src/`.
Der Kfz-Gutachter-Trainer hat seine Inhalte direkt in `src/kfz.html` (Listen `CARDS` und `QUIZ`).
Nach einer Änderung `python3 tools/build.py` ausführen; das erzeugt alle vier Apps und die Startseite (`src/start.html`) neu.
