# Splits a G-code line into words, e.g. "G1 X10 Y-2.5 F1800 ; comment"
# -> [("G", 1.0), ("X", 10.0), ("Y", -2.5), ("F", 1800.0)]


class GCodeError(Exception):
    pass


def _strip_comments(line):
    line = line.split(";", 1)[0]
    result = ""
    depth = 0
    for c in line:
        if c == "(":
            depth += 1
        elif c == ")":
            if depth == 0:
                raise GCodeError("')' without '('")
            depth -= 1
        elif depth == 0:
            result += c
    if depth:
        raise GCodeError("comment not closed")
    return result


def parse(line):
    text = _strip_comments(line).upper()
    text = "".join(text.split())
    if text.startswith("N"):            # skip line number
        i = 1
        while i < len(text) and text[i].isdigit():
            i += 1
        text = text[i:]
        if "*" in text:                 # checksum
            text = text.split("*", 1)[0]
    words = []
    i = 0
    while i < len(text):
        letter = text[i]
        if not letter.isalpha():
            raise GCodeError("unexpected character '%s'" % letter)
        j = i + 1
        while j < len(text) and (text[j].isdigit() or text[j] in ".-+"):
            j += 1
        number = text[i + 1:j]
        if not number:
            raise GCodeError("'%s' without number" % letter)
        try:
            words.append((letter, float(number)))
        except ValueError:
            raise GCodeError("not a number: '%s'" % number)
        i = j
    return words
