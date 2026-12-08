
import re
from pathlib import Path

file = Path("data/TheatrumOrbisTerrarum.xml")

# Old references mapped to new personography IDs
replacements = {
    "ortelius": "ORTE1",
    "norton": "NORT1",
    "james1": "JAME1",
    "philip2": "PHIL1",
    "cicero": "CICE1",
    "seneca": "SENE1",
    "salustius": "SALU1",
    "paulinus": "PAUL1",
    "philostratus": "PHIL2",
    "isocrates": "ISOC1",
    "varro": "VARR1",
    "eratosthenes": "ERAT1",
    "augustine": "AUGU1",
    "lucane": "LUCA1",
    "orosius": "OROS1",
    "strabo": "STRA1",
    "silenus": "SILE1",
    "elianus": "ELIA1",
    "midas": "MIDA1",
    "aristotle": "ARIS1",
    "plato": "PLAT1",
    "herodotus": "HERO1",
    "pliny": "PLIN1",
    "mela": "MELA1",
    "dionysius": "DION1",
    "plutarch": "PLUT1",
    "alexander": "ALEX1",
    "iornandes": "IORN1",
    "arrianus": "ARRI1",
    "diodorus": "DIOD1",
    "polybius": "POLY1",
    "ptolemy": "PTOL1",
    "orpheus": "ORPH1",
    "isidorus": "ISID1",
}

text = file.read_text(encoding="utf-8")

# Replace references only inside persName opening tags
def replace_ref(match):
    old_id = match.group(2)
    new_id = replacements.get(old_id.lower())

    if new_id:
        return match.group(1) + new_id + match.group(3)

    return match.group(0)

text, count = re.subn(
    r'(<persName\b[^>]*\bref=["\']#)([^"\']+)(["\'])',
    replace_ref,
    text
)

# Remove duplicate line breaks immediately before persName
text = re.sub(
    r'<lb\s*/>\s*<lb\s*/>(\s*<persName\b)',
    r'<lb/>\1',
    text
)

# Save backup before modifying original file
backup = file.with_suffix(".xml.bak")
backup.write_bytes(file.read_bytes())

file.write_text(text, encoding="utf-8")

print(f"Updated {count} person references.")
print(f"Backup saved to {backup}")
