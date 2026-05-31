from iterators_generator import *


def test_iterator_values():
    assert get_iterator_values() == [10, 20, 30]


def test_even_numbers():
    assert list(even_numbers()) == [2, 4, 6]


def test_generator2():
    assert list(generator2()) == [1, 2, 3, 4]


def test_double_numbers():
    assert list(double_numbers()) == [
        0, 2, 4, 6, 8,
        10, 12, 14, 16, 18
    ]


def test_lazy_generator():
    gen = lazy_generator()

    assert next(gen) == 0
    assert next(gen) == 1


def test_combine_lists():
    assert combine_lists() == [1, 2, 3, 4]


def test_slice_iterator():
    assert slice_iterator() == [0, 1, 2, 3, 4]


def test_group_numbers():
    assert group_numbers() == {
        1: [1, 1],
        2: [2, 2],
        3: [3, 3]
    }


def test_color_size_product():
    assert color_size_product() == [
        ("Red", "S"),
        ("Red", "M"),
        ("Blue", "S"),
        ("Blue", "M")
    ]