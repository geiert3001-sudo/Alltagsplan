# Tagesplan-Kalender (15.12.2026 bis 03.01.2027)

- `plan.ics` ist der fertige Kalender (91 Termine).
- `generate_ics.py` erzeugt `plan.ics`. Zeiten und Termine änderst du im Block `PLAN`.
  Danach `python3 generate_ics.py` ausführen und `plan.ics` neu hochladen.

## Auf GitHub veröffentlichen

1. Auf github.com ein neues **öffentliches** Repository anlegen, z. B. `tagesplan`.
2. **Add file > Upload files**, `plan.ics` und `generate_ics.py` hochladen, **Commit changes**.
3. **Settings > Pages**: Source = *Deploy from a branch*, Branch = `main`, Ordner `/ (root)`, **Save**.
4. Nach ca. 1 Minute ist der Kalender erreichbar unter:
   `https://DEIN-GITHUB-NAME.github.io/tagesplan/plan.ics`

Hinweis: Ein öffentliches Repo kann jeder sehen, der den Link kennt. Im Kalender stehen nur allgemeine Titel, keine privaten Termine.

## Auf dem iPhone abonnieren

**Einstellungen > Apps > Kalender > Kalenderaccounts > Account hinzufügen > Andere > Kalenderabo hinzufügen**
(je nach iOS-Version heißt der Pfad **Einstellungen > Kalender > Accounts**).
Den Link von oben eingeben, **Weiter**, **Sichern**.

Wenn du die Datei später auf GitHub austauschst, aktualisiert sich der Kalender auf dem iPhone von selbst (Abrufintervall ist von iOS abhängig, meist einige Stunden).
