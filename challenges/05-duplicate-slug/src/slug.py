import re


def slugify(value):
    return re.sub(r"[^a-zA-Z0-9]+", "-", value.strip()).strip("-")


def unique_slug(title, existing_slugs):
    base = slugify(title)
    candidate = base
    suffix = 2

    while candidate in existing_slugs:
        candidate = f"{base}-{suffix}"
        suffix += 1

    return candidate
