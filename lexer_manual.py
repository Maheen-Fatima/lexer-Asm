def tokenize(code):
    tokens = []
    i = 0
    keywords = {
        "fn": "T_FUNCTION", "int": "T_INT", "float": "T_FLOAT",
        "string": "T_STRING", "bool": "T_BOOL", "return": "T_RETURN",
        "if": "T_IF", "else": "T_ELSE", "while": "T_WHILE", "for": "T_FOR"
    }

    while i < len(code):
        c = code[i]

        # Skip whitespace
        if c.isspace():
            i += 1
            continue

        # for the Identifiers or Keywords
        if c.isalpha() or c == "_":
            start = i
            while i < len(code) and (code[i].isalnum() or code[i] == "_"):
                i += 1
            word = code[start:i]
            tokens.append((keywords.get(word, "T_IDENTIFIER"), word))

        # for the Numbers
        elif c.isdigit():
            start = i
            while i < len(code) and code[i].isdigit():
                i += 1
            tokens.append(("T_INTLIT", code[start:i]))

        # for the Strings
        elif c == '"':
            i += 1
            start = i
            while i < len(code) and code[i] != '"':
                if code[i] == "\\" and i + 1 < len(code):  #this is to handle escape
                    i += 2
                else:
                    i += 1
            tokens.append(("T_STRINGLIT", code[start:i]))
            i += 1  

        #this is for Multi-char operators
        elif code.startswith("==", i):
            tokens.append(("T_EQUALSOP", "==")); i += 2
        elif code.startswith("!=", i):
            tokens.append(("T_NEQ", "!=")); i += 2
        elif code.startswith("<=", i):
            tokens.append(("T_LTE", "<=")); i += 2
        elif code.startswith(">=", i):
            tokens.append(("T_GTE", ">=")); i += 2
        elif code.startswith("&&", i):
            tokens.append(("T_AND", "&&")); i += 2
        elif code.startswith("||", i):
            tokens.append(("T_OR", "||")); i += 2

        # this is for Single-char operators & symbols
        elif c == "=":
            tokens.append(("T_ASSIGNOP", "=")); i += 1
        elif c == ";":
            tokens.append(("T_SEMICOLON", ";")); i += 1
        elif c == ",":
            tokens.append(("T_COMMA", ",")); i += 1
        elif c == "(":
            tokens.append(("T_PARENL", "(")); i += 1
        elif c == ")":
            tokens.append(("T_PARENR", ")")); i += 1
        elif c == "{":
            tokens.append(("T_BRACEL", "{")); i += 1
        elif c == "}":
            tokens.append(("T_BRACER", "}")); i += 1
        else:
            raise RuntimeError(f"Unexpected character: {c}")

    return tokens

if __name__ == "__main__":
    with open("input.txt") as f:
        code = f.read()
    print(tokenize(code))
