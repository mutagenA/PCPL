from .circle import Circle
from .rectangle import Rectangle
from .square import Square


def create_figures(n):
    """Создать фигуры с размерами по номеру варианта."""
    return (
        Rectangle(n, n, "синий"),
        Circle(n, "зелёный"),
        Square(n, "красный"),
    )
