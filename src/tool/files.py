def read_files(path: str) -> str:
    with open(path, encoding="utf-8") as file:
        return file.read()


def write_files(path: str, content: str) -> str:
    with open(path, "w", encoding="utf-8") as file:
        file.write(content)
        return f"文件{path}写入成功({len(content)}字符)"
