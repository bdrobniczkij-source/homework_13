import re


def normalize_tag(text):
    # U+2800 — пустой символ Брайля из примеров задания.
    tag = re.sub(r"^[\s\u2800]+|[\s\u2800]+\Z", "", text)
    if not tag:
        raise ValueError("Пустой тег")
    return tag.lower()
