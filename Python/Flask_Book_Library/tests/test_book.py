"""Extended unit test suite for the Book class.

Scope (per task 1):
- valid data,
- invalid data,
- SQL and JavaScript injection attempts,
- extreme cases.
"""
import pytest

from project.books.models import Book


def make(name="Lalka", author="Boleslaw Prus", year=1890, btype="Novel"):
    return Book(name, author, year, btype)


# --- valid data ------------------------------------------------------------

def test_valid_book():
    b = make()
    assert b.name == "Lalka"
    assert b.author == "Boleslaw Prus"
    assert b.year_published == 1890


def test_valid_author():
    b = make(name="Zemsta", author="Aleksander Fredro")
    assert b.author == "Aleksander Fredro"


def test_year_as_text_is_converted():
    b = make(year="2001")
    assert b.year_published == 2001


def test_whitespace_is_trimmed():
    b = make(name="  Pan Tadeusz  ")
    assert b.name == "Pan Tadeusz"


# --- invalid data ----------------------------------------------------------

def test_empty_name():
    with pytest.raises(ValueError):
        make(name="")


def test_name_too_long():
    with pytest.raises(ValueError):
        make(name="A" * 65)


def test_year_not_a_number():
    with pytest.raises(ValueError):
        make(year="long ago")


def test_year_out_of_range():
    with pytest.raises(ValueError):
        make(year=3000)


def test_year_negative():
    with pytest.raises(ValueError):
        make(year=-5)


# --- SQL injection ---------------------------------------------------------

def test_sql_injection_name():
    with pytest.raises(ValueError):
        make(name="Robert'); DROP TABLE books;--")


def test_sql_injection_or():
    with pytest.raises(ValueError):
        make(author="' OR '1'='1")


# --- JavaScript injection (XSS) --------------------------------------------

def test_xss_script_tag():
    with pytest.raises(ValueError):
        make(name="<script>alert(1)</script>")


def test_xss_img_onerror():
    with pytest.raises(ValueError):
        make(author='<img src=x onerror=alert(1)>')


# --- extreme cases ---------------------------------------------------------

def test_name_at_length_limit():
    b = make(name="A" * 64)
    assert len(b.name) == 64


def test_year_lower_bound():
    assert make(year=0).year_published == 0


def test_year_upper_bound():
    assert make(year=2100).year_published == 2100


def test_name_only_whitespace():
    with pytest.raises(ValueError):
        make(name="     ")


def test_special_characters_rejected():
    with pytest.raises(ValueError):
        make(name="Title #1 @ 50%")
