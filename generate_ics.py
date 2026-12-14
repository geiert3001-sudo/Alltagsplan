#!/usr/bin/env python3
"""Erzeugt plan.ics (Tagesplan 15.12.2026 bis 03.01.2027) für ein iPhone-Kalender-Abo.

Anpassen: unten im Block PLAN die Einträge ändern, dann `python3 generate_ics.py` ausführen.
Die Termine bekommen stabile UIDs: Ändert sich nur die Uhrzeit, wird der Termin
auf dem iPhone aktualisiert statt doppelt angelegt.
"""
import hashlib
from datetime import date, datetime, timezone

CAL_NAME = "Tagesplan Dez-Jan"
OUT = "plan.ics"
TZ = "Europe/Berlin"

# ---------------------------------------------------------------------------
# Bausteine: (Start, Ende, Titel, Beschreibung, Erinnerung)
# Erinnerung: None | "start" (zum Beginn) | "-15" (15 Min vorher)
# ---------------------------------------------------------------------------


def wake(s="06:00", e="06:50", title="Aufstehen + Sport (40 Min)", alarm="start"):
    return (s, e, title,
            "Wasser trinken, kurz Tageslicht, dann 40 Minuten locker bewegen "
            "(Mobility, Laufen, Spaziergang). An Gym-Tagen darf der Morgen locker bleiben.",
            alarm)


def breakfast(s="06:50", e="07:30"):
    return (s, e, "Frühstück + Mindset (5 Min)",
            "Frühstück mit Eiweiß. Mindset: 2 Min ruhig atmen, 1 Satz: Was ist heute wichtig? "
            "1 Satz Dankbarkeit.", None)


def work(s, e, title="Arbeit (Werkstudent)"):
    return (s, e, title, "", None)


def gym(s, e, optional=False):
    return (s, e, "Gym" + (" (optional)" if optional else ""),
            "Krafttraining 60-75 Min. Fällt das Studio aus: 40 Min Bodyweight.", None)


def feierabend(s="17:00", e="17:05"):
    return (s, e, "Feierabend-Ritual",
            "Laptop zu, 3 To-dos für morgen notieren. Abend ist frei.", None)


def weekly(s="20:00", e="20:20"):
    return (s, e, "Wochenplanung (20 Min)",
            "Nächste Woche: Termine, Arbeitsblöcke und Gym-Tage festlegen.", None)


def read(title="Buch lesen (Handy weg)"):
    return ("21:45", "22:30", title,
            "Handy weg, Buch lesen. 22:30 Licht aus (7,5 h Schlaf). "
            "Abend-Mindset (3 Zeilen): Was lief gut? Was war schwer? Erste Aufgabe morgen?",
            "-15")


# ---------------------------------------------------------------------------
# PLAN
# ---------------------------------------------------------------------------
PLAN = {
    # Woche 1
    date(2026, 12, 15): [wake(), breakfast(), work("07:30", "09:15"),
                         feierabend("17:30", "17:35"), read()],
    date(2026, 12, 16): [wake(), breakfast(), gym("12:30", "13:45"),
                         work("14:00", "17:00"), feierabend(), read()],
    date(2026, 12, 17): [wake("06:00", "06:40"),
                         ("06:40", "07:00", "Frühstück to go", "", None),
                         ("07:00", "08:00", "Fahrt ins Office", "", None),
                         work("08:00", "16:00", "Arbeit im Office (ca. 7,5 h)"),
                         ("16:00", "17:00", "Rückfahrt", "", None), read()],
    date(2026, 12, 18): [wake(), breakfast(), work("07:30", "09:15"),
                         gym("13:30", "14:45"), work("15:00", "17:00"),
                         feierabend(), read()],
    date(2026, 12, 19): [wake(), breakfast(),
                         work("07:30", "09:30", "Arbeitspuffer (optional, 2 h)"),
                         ("14:00", "15:30", "Haushalt (Wäsche, Einkauf)", "", None), read()],
    date(2026, 12, 20): [wake(), breakfast(), gym("10:00", "11:15"),
                         weekly("18:00", "18:20"), read()],
    # Woche 2
    date(2026, 12, 21): [wake(), breakfast(), work("07:30", "12:00"),
                         gym("12:15", "13:30"),
                         ("13:30", "14:15", "Mittagspause", "", None),
                         ("14:15", "15:15", "Lernblock", "", None),
                         feierabend("17:30", "17:35"), read()],
    date(2026, 12, 22): [wake("06:05", "06:45", "Aufstehen + Sport kompakt (40 Min)"),
                         ("06:45", "07:15", "Frühstück + Packen", "", None),
                         ("08:00", "11:00", "Zugfahrt: Arbeit (optional, ca. 3 h)",
                          "Nur wenn WLAN und Erlaubnis passen; sonst lesen oder ausruhen.", None),
                         read()],
    date(2026, 12, 23): [wake(), breakfast(), work("08:30", "12:30"),
                         gym("14:00", "15:15"), feierabend(), read()],
    date(2026, 12, 24): [wake("06:15", "06:55"), work("08:00", "10:00"),
                         ("10:00", "13:00", "Vorbereitungen + Puffer", "", None), read()],
    date(2026, 12, 25): [wake("07:00", "07:40"), gym("10:30", "11:45", optional=True), read()],
    date(2026, 12, 26): [wake("06:15", "06:55"), read("Buch lesen (optional)")],
    date(2026, 12, 27): [wake("06:15", "06:55"), gym("10:00", "11:15", optional=True),
                         weekly(), read()],
    date(2026, 12, 28): [wake("06:15", "06:55"),
                         ("11:30", "14:30", "Zugfahrt: Arbeit (optional, ca. 3 h)",
                          "Nur wenn WLAN und Erlaubnis passen; sonst lesen.", None),
                         read()],
    # Woche 3
    date(2026, 12, 29): [("06:00", "06:15", "Aufstehen, Wasser, Licht", "", "start"),
                         gym("06:15", "07:15"), work("07:30", "12:00"),
                         work("14:00", "16:30"), feierabend("16:30", "16:35"), read()],
    date(2026, 12, 30): [wake(), breakfast(), work("07:30", "12:00"),
                         work("14:00", "16:00"), feierabend("16:00", "16:05"), read()],
    date(2026, 12, 31): [wake(), breakfast(), work("08:00", "12:00"),
                         ("12:30", "13:30", "Packen, Fahrt nach Leipzig", "", None)],
    date(2027, 1, 1): [wake("08:00", "08:40", "Sport ruhig (40 Min)", alarm=None),
                       gym("11:00", "12:15", optional=True), read()],
    date(2027, 1, 2): [wake("07:00", "07:40", "Sport locker (40 Min)", alarm=None)],
    date(2027, 1, 3): [wake("07:30", "08:10", "Sport locker (40 Min)", alarm=None),
                       weekly("20:30", "20:50"), read()],
}

# ---------------------------------------------------------------------------
# iCalendar-Erzeugung
# ---------------------------------------------------------------------------
VTIMEZONE = [
    "BEGIN:VTIMEZONE",
    f"TZID:{TZ}",
    "BEGIN:DAYLIGHT",
    "TZOFFSETFROM:+0100",
    "TZOFFSETTO:+0200",
    "TZNAME:CEST",
    "DTSTART:19700329T020000",
    "RRULE:FREQ=YEARLY;BYMONTH=3;BYDAY=-1SU",
    "END:DAYLIGHT",
    "BEGIN:STANDARD",
    "TZOFFSETFROM:+0200",
    "TZOFFSETTO:+0100",
    "TZNAME:CET",
    "DTSTART:19701025T030000",
    "RRULE:FREQ=YEARLY;BYMONTH=10;BYDAY=-1SU",
    "END:STANDARD",
    "END:VTIMEZONE",
]


def esc(text):
    return (text.replace("\\", "\\\\").replace(";", "\\;")
            .replace(",", "\\,").replace("\n", "\\n"))


def fold(line):
    """Zeilen auf max. 75 Byte umbrechen (RFC 5545), ohne UTF-8-Zeichen zu zerteilen."""
    parts, cur, curb = [], "", 0
    for ch in line:
        n = len(ch.encode("utf-8"))
        if curb + n > 75:
            parts.append(cur)
            cur, curb = " " + ch, 1 + n
        else:
            cur += ch
            curb += n
    parts.append(cur)
    return "\r\n".join(parts)


def stamp(d, hhmm):
    return d.strftime("%Y%m%d") + "T" + hhmm.replace(":", "") + "00"


def build():
    now = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ")
    lines = [
        "BEGIN:VCALENDAR",
        "VERSION:2.0",
        "PRODID:-//Tagesplan//DE",
        "CALSCALE:GREGORIAN",
        "METHOD:PUBLISH",
        f"X-WR-CALNAME:{esc(CAL_NAME)}",
        f"X-WR-TIMEZONE:{TZ}",
        "REFRESH-INTERVAL;VALUE=DURATION:PT6H",
        "X-PUBLISHED-TTL:PT6H",
    ] + VTIMEZONE
    count = 0
    for d in sorted(PLAN):
        for (s, e, title, desc, alarm) in PLAN[d]:
            assert s < e, f"Ende vor Start: {d} {title}"
            uid = hashlib.sha1(f"{d}|{s}|{title}".encode()).hexdigest()[:20] + "@tagesplan"
            lines += [
                "BEGIN:VEVENT",
                f"UID:{uid}",
                f"DTSTAMP:{now}",
                f"DTSTART;TZID={TZ}:{stamp(d, s)}",
                f"DTEND;TZID={TZ}:{stamp(d, e)}",
                f"SUMMARY:{esc(title)}",
            ]
            if desc:
                lines.append(f"DESCRIPTION:{esc(desc)}")
            lines += ["TRANSP:OPAQUE", "STATUS:CONFIRMED"]
            if alarm:
                trig = "PT0S" if alarm == "start" else f"-PT{alarm.lstrip('-')}M"
                lines += ["BEGIN:VALARM", "ACTION:DISPLAY",
                          f"DESCRIPTION:{esc(title)}", f"TRIGGER:{trig}", "END:VALARM"]
            lines.append("END:VEVENT")
            count += 1
    lines.append("END:VCALENDAR")
    with open(OUT, "w", encoding="utf-8", newline="") as f:
        f.write("\r\n".join(fold(l) for l in lines) + "\r\n")
    print(f"{count} Termine in {OUT} geschrieben")


if __name__ == "__main__":
    build()
