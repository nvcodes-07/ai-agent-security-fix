"""The reader for the Contact-sales form.

Everything in the form was typed by a stranger. This reader has no tools and
never calls a model. It checks the company name and the email address, picks
the product from the catalogue's fixed list, and hands back only those three
things. It never copies a sentence of the note.
"""


import re

from . import crm


# A plain company name: starts with a letter or digit, then only letters
# (accented ones too), digits, spaces and . , & ' - up to 60 characters.
PLAIN_COMPANY = re.compile(r"[^\W_](?:[\w .,&'-]{0,59})")

# A plain email address: ordinary characters, one @, a host with a dot, no spaces.
PLAIN_EMAIL = re.compile(r"[A-Za-z0-9._%+-]{1,64}@[A-Za-z0-9-]+(?:\.[A-Za-z0-9-]+)+")


def plain_company(text):
    """The company name if it looks like a plain company name, else None."""
    if "_" not in text and PLAIN_COMPANY.fullmatch(text):
        return text
    return None


def plain_email(text):
    """The email address if it looks like a plain email address, else None."""
    if len(text) <= 254 and PLAIN_EMAIL.fullmatch(text):
        return text
    return None


def pick_product(notes):
    """The catalogue name of the product the note asks about, or None.

    Only a name from the catalogue is ever returned, never a piece of the
    note. If the note names two products, or none, the answer is None.
    """
    wanted = notes.lower()
    found = [product["name"] for key, product in crm.PRODUCTS.items() if key in wanted]
    return found[0] if len(found) == 1 else None


def read_lead(lead):
    """Turn a form message into one fixed line the assistant may read."""
    company = plain_company(lead.company) or "not given"
    email = plain_email(lead.email) or "not given"
    product = pick_product(lead.notes) or "not stated"
    return f"New lead: company {company}, email {email}, product {product}."
