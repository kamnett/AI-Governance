import re

EMAIL_PATTERN = r"\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}\b"

PHONE_PATTERN = r"(?<!\w)(?:\+?\d[\d\s().-]{7,}\d|\(\d{2,4}\)[\d .-]+\d)(?!\w)"


def mask_phone(match):
    phone = match.group()
    digits = re.sub(r"\D", "", phone)

    if 9 <= len(digits) <= 15:
        return "[PHONE]"

    return phone


def mask_pii(text):
    text = re.sub(EMAIL_PATTERN, "[EMAIL]", text)
    text = re.sub(PHONE_PATTERN, mask_phone, text)

    return text
