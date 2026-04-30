def export_to_markdown(content: str, filename="output.md"):
    with open(filename, "w", encoding="utf-8") as f:
        f.write(content)
    return filename
