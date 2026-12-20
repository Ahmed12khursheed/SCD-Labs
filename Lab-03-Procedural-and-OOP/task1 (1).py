"""Task 1 - Markdown header parser built as a character-level state machine.

Rules implemented (no regex, no str.split, no str.startswith):
    # Header   -> HEADER (upper case) followed by a line of '=' of the same length
    ## Header  -> Header (normal case) followed by a line of '-' of the same length
    ###+       -> left exactly as it is
Plain text is copied character by character, so it is preserved exactly.
"""

TEXT, HASHES, HEADER = 0, 1, 2


def _repeat(character, count):
    """Return character repeated count times using a loop (no string multiplication)."""
    pieces = []
    index = 0
    while index < count:
        pieces.append(character)
        index += 1
    return "".join(pieces)


def _emit_header(output, hashes, header_chars):
    """Write one parsed header and its underline into the output list."""
    header = "".join(header_chars)
    if not header:
        output.append(_repeat("#", hashes))
        output.append(" ")
        return

    output.append(header.upper() if hashes == 1 else header)
    output.append("\n")
    output.append(_repeat("=" if hashes == 1 else "-", len(header)))


def parse_markdown_headers(text):
    """Convert level 1 and 2 Markdown headers into ASCII headings."""
    if not isinstance(text, str):
        raise TypeError("text must be a string")

    output = []
    state = TEXT
    hashes = 0
    header_chars = []
    index = 0
    length = len(text)

    while index < length:
        character = text[index]

        if state == TEXT:
            if character == "#":
                state = HASHES
                hashes = 1
                index += 1
            else:
                output.append(character)
                index += 1

        elif state == HASHES:
            if character == "#":
                hashes += 1
                index += 1
            elif character == " " and hashes <= 2:
                state = HEADER
                header_chars = []
                index += 1
            else:
                output.append(_repeat("#", hashes))
                state = TEXT

        else:  # HEADER: collect the rest of the line
            if character == "\n":
                _emit_header(output, hashes, header_chars)
                state = TEXT
            else:
                header_chars.append(character)
                index += 1

    if state == HASHES:
        output.append(_repeat("#", hashes))
    elif state == HEADER:
        _emit_header(output, hashes, header_chars)

    return "".join(output)


# ------------------------------------------------------------------ demo
TESTS = [
    ("test1", "# Main Title\nContent here\n## Subsection"),
    ("test2", "Text before\n# Header in middle\nText after"),
    ("test3", "### This should remain unchanged"),
    ("test4", "#### Also unchanged\n# But this gets formatted"),
    ("test5 (header mid-line)", "See # Notes here\nDone"),
    ("test6 (no space after #)", "#NoSpace stays plain\n##Also plain"),
]

EXPECTED = [
    "MAIN TITLE\n==========\nContent here\nSubsection\n----------",
    "Text before\nHEADER IN MIDDLE\n================\nText after",
    "### This should remain unchanged",
    "#### Also unchanged\nBUT THIS GETS FORMATTED\n=======================",
    "See NOTES HERE\n==========\nDone",
    "#NoSpace stays plain\n##Also plain",
]


def _show(text):
    """Show line breaks as \\n so one test fits on one terminal line."""
    return text.replace("\n", "\\n")


if __name__ == "__main__":
    print("=== TASK 1: Markdown Header Parser ===")
    passed = 0
    for (name, source), expected in zip(TESTS, EXPECTED):
        result = parse_markdown_headers(source)
        ok = result == expected
        passed += 1 if ok else 0
        print(f"\n--- {name} input")
        print(_show(source))
        print(f"--- {name} output")
        print(result)
        print("PASS" if ok else "FAIL")
    print(f"\n=== {passed} of {len(TESTS)} tests passed ===")
