# PYTEST IN DEPTH (UNIT TESTING)

# Pytest is a testing framework used to
# write simple and scalable test cases.

import pytest


# 1. BASIC TEST FUNCTION

#def add(a, b):
   # return a + b


#def test_add():
    #assert add(2, 3) == 5


# 2. FIXTURES (@pytest.fixture)

# Fixtures are used to setup reusable test data

@pytest.fixture
def sample_data():
    return {"name": "Ritika", "age": 21}


def test_sample_data(sample_data):
    assert sample_data["name"] == "Ritika"


# 3. FIXTURE SCOPES

# scope options:
# function → default (runs every test)
# class → runs once per class
# module → runs once per file
# session → runs once per full test session

@pytest.fixture(scope="function")
def db_connection():
    print("Setup DB connection")
    yield "connection"
    print("Close DB connection")


def test_db(db_connection):
    assert db_connection == "connection"


# 4. PARAMETRIZED TESTING

def add(a, b):
    return a + b

@pytest.mark.parametrize(
    "a,b,result",
    [
        (2, 3, 5),
        (10, 5, 15),
        (1, 1, 2)
    ]
)
def test_add_multiple(a, b, result):
    assert add(a, b) == result

# 5. MARKERS (@pytest.mark.slow)

@pytest.mark.slow
def test_slow_operation():
    import time
    time.sleep(1)
    assert True


# 6. EXPECTED EXCEPTIONS (pytest.raises)

def divide(a, b):
    return a / b


def test_divide_by_zero():
    with pytest.raises(ZeroDivisionError):
        divide(10, 0)


# 7. CONFTTEST.PY (SHARED FIXTURES)

# conftest.py is a special file used to
# share fixtures across multiple test files

"""
# conftest.py example:

import pytest

@pytest.fixture
def user():
    return {"id": 1, "name": "Admin"}
"""

# Now any test file can directly use `user` fixture


# 8. PYTEST COVERAGE

# Run in terminal:

"""
pytest --cov=src --cov-report=html
"""

# This generates:
# htmlcov/index.html

# It shows:
# - which lines are tested
# - which are not tested
# - coverage percentage

# Goal:
# Aim for 80%+ coverage in real projects


# 9. COVERAGE BADGE (README)

"""
Add in README:

![coverage](https://img.shields.io/badge/coverage-80%25-green)
"""

# Used in professional GitHub projects


# 10. REAL-WORLD FLOW SUMMARY

# pytest flow in real projects:

# 1. Setup data -> fixtures
# 2. Write test cases
# 3. Run tests
# 4. Check failures
# 5. Improve code
# 6. Check coverage