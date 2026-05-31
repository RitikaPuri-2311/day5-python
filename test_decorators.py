from decorators import *


def test_basic_decorator():
    assert hello() == "Before | Hello World | After"


def test_repeat_decorator():
    assert greet() == ["Hi!", "Hi!", "Hi!"]


def test_stacked_decorators():
    assert text() == "<b><i>Hello</i></b>"


def test_timer_decorator():
    result = add(2, 3)

    assert result["result"] == 5
    assert result["time_taken"] >= 0


def test_fibonacci():
    assert fib(10) == 55


def test_cached_property():
    obj = Data(5)

    assert obj.expensive == 25
    assert obj.expensive == 25


def test_class_decorator():
    user = User("Ritika", 22)

    assert "Ritika" in repr(user)