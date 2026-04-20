import re

def normalize_synonyms_text(text: str, synonym_map: dict[str, str]) -> str:
    # Tüm sinonimlerden tek bir pattern derle (uzun olanlar önce — önemli!)
    sorted_synonyms = sorted(synonym_map.keys(), key=len, reverse=True)
    pattern = re.compile(
        r"(?<![a-zA-ZçÇğĞıİöÖşŞüÜ])"
        + "(" + "|".join(re.escape(s) for s in sorted_synonyms) + ")"
        + r"(?![a-zA-ZçÇğĞıİöÖşŞüÜ])",
        re.IGNORECASE | re.UNICODE
    )

    def replace(match):
        return synonym_map.get(match.group(0).lower(), match.group(0))

    return pattern.sub(replace, text)