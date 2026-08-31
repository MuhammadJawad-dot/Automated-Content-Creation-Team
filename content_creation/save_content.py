from pathlib import Path


def save_content(content, filename="final_article.md"):

    output_directory = Path("output")

    output_directory.mkdir(
        exist_ok=True
    )

    file_path = output_directory / filename

    with open(
        file_path,
        "w",
        encoding="utf-8"
    ) as file:

        file.write(str(content))

    return file_path