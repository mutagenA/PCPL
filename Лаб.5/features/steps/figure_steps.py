from behave import given, then, when

from lab_python_oop.factory import create_figures


@given("номер варианта {variant:d}")
def set_variant(context, variant):
    context.variant = variant


@when("создаются фигуры для этого варианта")
def make_figures(context):
    context.figures = create_figures(context.variant)


@then('создана фигура "{name}" цвета "{color}"')
def check_figure_and_color(context, name, color):
    matches = [figure for figure in context.figures if figure.get_name() == name]
    assert len(matches) == 1, f"Ожидалась одна фигура «{name}», найдено {len(matches)}"
    context.figure = matches[0]
    actual_color = context.figure.color.color
    assert actual_color == color, f"Ожидался цвет «{color}», получен «{actual_color}»"


@then("ширина прямоугольника равна {width:d}, высота равна {height:d}")
def check_rectangle_dimensions(context, width, height):
    actual = (context.figure.width, context.figure.height)
    assert actual == (width, height), f"Размеры прямоугольника: {actual}"


@then("радиус круга равен {radius:d}")
def check_circle_radius(context, radius):
    actual = context.figure.radius
    assert actual == radius, f"Радиус круга: {actual}"


@then("сторона квадрата равна {side:d}")
def check_square_side(context, side):
    actual = (context.figure.width, context.figure.height)
    assert actual == (side, side), f"Размеры квадрата: {actual}"


@then("площадь с точностью до двух знаков равна {area:f}")
def check_area(context, area):
    actual = round(context.figure.area(), 2)
    assert actual == area, f"Ожидалась площадь {area:.2f}, получено {actual:.2f}"
