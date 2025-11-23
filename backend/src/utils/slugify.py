import re
import uuid

def slugify(text: str) -> str:
    text = text.lower()
    text = re.sub(r"[^a-z0-9]+", "-", text)
    text = text.strip("-")
    return text

def generate_slug(name: str) -> str:
    base = slugify(name)
    unique_part = uuid.uuid4().hex[:6]  # short unique id
    return f"{base}-{unique_part}"
