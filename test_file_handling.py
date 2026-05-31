from file_handling import (
    write_text_file,
    read_text_file,
    append_text_file,
    write_json,
    read_json,
    file_exists,
    get_file_name,
    get_file_extension,
)


def test_write_and_read_text(tmp_path):
    file = tmp_path / "notes.txt"

    write_text_file(file, "Hello Python")

    assert read_text_file(file) == "Hello Python"


def test_append_text(tmp_path):
    file = tmp_path / "notes.txt"

    write_text_file(file, "Hello")
    append_text_file(file, " Python")

    assert read_text_file(file) == "Hello Python"


def test_json_write_read(tmp_path):
    file = tmp_path / "user.json"

    data = {
        "name": "Ritika",
        "age": 22
    }

    write_json(file, data)

    result = read_json(file)

    assert result["name"] == "Ritika"
    assert result["age"] == 22


def test_file_exists(tmp_path):
    file = tmp_path / "sample.txt"

    write_text_file(file, "data")

    assert file_exists(file) is True


def test_get_file_name():
    assert get_file_name("data/sample.txt") == "sample.txt"


def test_get_file_extension():
    assert get_file_extension("data/sample.txt") == ".txt"