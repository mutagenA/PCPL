from rk2 import CompOrch, Composition, Orchestra, task1, task2, task3


def test_task1_returns_only_titles_starting_with_cyrillic_a():
    orchestras = [Orchestra(1, "Камерный"), Orchestra(2, "Струнный")]
    compositions = [
        Composition(1, "Адажио", 9, 2),
        Composition(2, "Болеро", 15, 1),
        Composition(3, "Аве Мария", 6, 1),
        Composition(4, "Allegro", 8, 2),
    ]

    assert task1(compositions, orchestras) == [
        ("Аве Мария", "Камерный"),
        ("Адажио", "Струнный"),
    ]


def test_task2_sorts_orchestras_by_minimum_duration_and_omits_empty_ones():
    orchestras = [
        Orchestra(1, "Симфонический"),
        Orchestra(2, "Камерный"),
        Orchestra(3, "Духовой"),
    ]
    compositions = [
        Composition(1, "Шехеразада", 45, 1),
        Composition(2, "Болеро", 15, 1),
        Composition(3, "Аве Мария", 6, 2),
    ]

    assert task2(compositions, orchestras) == [
        ("Камерный", 6),
        ("Симфонический", 15),
    ]


def test_task3_keeps_multiple_orchestras_and_sorts_by_composition_title():
    orchestras = [Orchestra(1, "Камерный"), Orchestra(2, "Духовой")]
    compositions = [
        Composition(1, "Болеро", 15, 1),
        Composition(2, "Аве Мария", 6, 2),
        Composition(3, "Шехеразада", 45, 1),
    ]
    links = [CompOrch(1, 1), CompOrch(2, 2), CompOrch(1, 2)]

    assert task3(compositions, orchestras, links) == [
        ("Аве Мария", "Камерный"),
        ("Аве Мария", "Духовой"),
        ("Болеро", "Камерный"),
    ]
