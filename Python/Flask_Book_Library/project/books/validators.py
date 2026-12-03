import re

# Allowed characters: letters (incl. accented), digits, space and . , ' -
TEXT_PATTERN = re.compile(r"^[\w .,'-]{1,64}$")


def validate_text(field, value):
    value = str(value).strip()
    if not TEXT_PATTERN.fullmatch(value):
        raise ValueError(f'{field}: invalid characters or length')
    return value


def validate_int(field, value, low, high):
    try:
        value = int(value)
    except (TypeError, ValueError):
        raise ValueError(f'{field}: a number is required')
    if not low <= value <= high:
        raise ValueError(f'{field}: out of range {low}-{high}')
    return value
