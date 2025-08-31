import re

# Define token rules using regex
token_specification = [
    ("T_FUNCTION",   r"\bfn\b"),
    ("T_INT",        r"\bint\b"),
    ("T_FLOAT",      r"\bfloat\b"),
    ("T_STRING",     r"\bstring\b"),
    ("T_BOOL",       r"\bbool\b"),
    ("T_RETURN",     r"\breturn\b"),
    ("T_IF",         r"\bif\b"),
    ("T_ELSE",       r"\belse\b"),
    ("T_WHILE",      r"\bwhile\b"),
    ("T_FOR",        r"\bfor\b"),

    ("T_FLOATLIT",   r"\d+\.\d+"),  # The backslash \ is needed because in regex, . normally means "any character."
    ("T_INTLIT",     r"\d+"),     # \d → means a digit (0–9) and + → means one or more times.
    ("T_STRINGLIT",  r"\"(\\.|[^\\\"])*\""),  # handles escaped chars
    ("T_IDENTIFIER", r"[a-zA-Z_][a-zA-Z0-9_]*"),

    ("T_EQUALSOP",   r"=="),
    ("T_ASSIGNOP",   r"="),
    ("T_NEQ",        r"!="),
    ("T_LTE",        r"<="),
    ("T_GTE",        r">="),
    ("T_AND",        r"&&"),
    ("T_OR",         r"\|\|"),

    ("T_PARENL",     r"\("),
    ("T_PARENR",     r"\)"),
    ("T_BRACEL",     r"\{"),
    ("T_BRACER",     r"\}"),
    ("T_SEMICOLON",  r";"),
    ("T_COMMA",      r","),

    ("T_WS",         r"[ \t\n]+"),   # whitespace
    ("T_MISMATCH",   r"."),          # error
]

token_regex = "|".join(f"(?P<{name}>{pattern})" for name, pattern in token_specification)
 # for name, pattern in token_specification → Goes through each pair like: name = "T_EQUALSOP", pattern = "=="
   # f"(?P<{name}>{pattern})" → Creates a named regex group. Example: For "T_EQUALSOP", "==" → it makes "(?P<T_EQUALSOP>==)"

def tokenize(code):
    tokens = []
    for match in re.finditer(token_regex, code): # Each time it finds something, it gives it as match.
        kind = match.lastgroup # which token type it matched (like T_INTLIT, T_IDENTIFIER, etc.).
        value = match.group() # the actual text it found (like "abc", "==", "42", etc.).
        if kind == "T_WS":
            continue   # If it’s just whitespace (spaces, tabs, newlines), skip it.
        elif kind == "T_MISMATCH":
            raise RuntimeError(f"Unexpected token: {value}")
        else:
            tokens.append((kind, value))  # Otherwise, keep the token as a pair (type, text) inside the list.
    return tokens

if __name__ == "__main__":
    with open("input.txt") as f:
        code = f.read()
    print(tokenize(code))
