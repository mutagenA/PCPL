from math import pi

import pytest

from lab_python_oop.circle import Circle
from lab_python_oop.factory import create_figures
from lab_python_oop.rectangle import Rectangle
from lab_python_oop.square import Square


def test_rectangle_area_uses_width_and_height():
    assert Rectangle(3, 5, "синий").area() == 15


def test_circle_area_uses_squared_radius():
    assert Circle(2, "зелёный").area() == pytest.approx(4 * pi)


def test_square_area_uses_side_twice():
    assert Square(4, "красный").area() == 16


def test_create_figures_returns_all_shapes_in_display_order():
    figures = create_figures(5)

    assert tuple(type(figure) for figure in figures) == (Rectangle, Circle, Square)
