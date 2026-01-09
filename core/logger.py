def log(msg, level="INFO"):
    prefix = {
        "INFO": "[*]",
        "SUCCESS": "[+]",
        "ERROR": "[-]"
    }.get(level.upper(), "[*]")
    print(f"{prefix} {msg}")
