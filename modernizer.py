def convert_to_python(code):
    # remove comments
    if "//" in code:
        parts = code.split("//")
        code = " ".join([p for p in parts if "public" in p])

    # keep only function with return
    if "public int" in code:
        start = code.find("public int")
        end = code.find("}", start)
        code = code[start:end+1]

    # conversion
    code = code.replace("public int", "def")
    code = code.replace("{", ":\n    ")
    code = code.replace("}", "")
    code = code.replace(";", "")

    return code.strip()