from textkit import slugify


def test_basic_slug():
    assert slugify("Hello World") == "hello-world"


def test_already_clean():
    assert slugify("clean") == "clean"


def test_consecutive_spaces_collapse():
    assert slugify("hello   world") == "hello-world"


def test_other_whitespace_collapse():
    assert slugify("hello\tworld") == "hello-world"
    assert slugify("hello\nworld") == "hello-world"
