from __future__ import annotations


def initials(full_name: str) -> str:
    """Return the capitalized initials of a name, separated by dots.

    Examples:
        initials("Ada Lovelace") -> "A.L."
        initials("grace hopper")  -> "G.H."
        initials("Madonna")       -> "M."

    Raises:
        ValueError: if the input is empty or only whitespace.
    """
    raise NotImplementedError


def format_email(first: str, last: str, domain: str) -> str:
    """Build a lowercase "first.last@domain" email address.

    All three parts are stripped of surrounding whitespace and lowercased.

    Examples:
        format_email("Ada", "Lovelace", "example.com")
            -> "ada.lovelace@example.com"

    Raises:
        ValueError: if any part is empty after stripping.
    """
    raise NotImplementedError


def title_case(sentence: str) -> str:
    """Return the sentence with each word's first letter upper-cased and the
    rest lower-cased. Words are separated by whitespace; a single space
    appears between words in the output.

    Do not use str.title() — build the result manually.

    Examples:
        title_case("hello WORLD from python")
            -> "Hello World From Python"

    Raises:
        ValueError: if the input is empty or only whitespace.
    """
    raise NotImplementedError
