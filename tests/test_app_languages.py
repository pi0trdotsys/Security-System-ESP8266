"""Every text of the Android app must exist in English (values) and Polish (values-pl)."""

import re
import xml.etree.ElementTree as ET
from pathlib import Path

MAIN = Path(__file__).resolve().parent.parent / "Security_System_App" / "app" / "src" / "main"


def strings(folder):
    root = ET.parse(MAIN / "res" / folder / "strings.xml").getroot()
    return {s.get("name"): s.text for s in root.iter("string") if s.get("translatable") != "false"}


def test_every_text_is_in_both_languages():
    english, polish = strings("values"), strings("values-pl")
    assert english.keys() == polish.keys()
    assert all(text and text.strip() for text in [*english.values(), *polish.values()])


def test_no_text_is_written_in_the_code():
    code = (MAIN / "java/com/example/securitysystemapp/MainActivity.java").read_text(encoding="utf-8")
    layout = (MAIN / "res/layout/activity_main.xml").read_text(encoding="utf-8")
    assert re.findall(r'"[^"]+"', code) == []
    assert re.findall(r'android:(?:text|contentDescription)="(?!@)[^"]+"', layout) == []
