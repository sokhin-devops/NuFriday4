"""Simple geometry helpers (Lesson 8 module example)."""

PI = 3.14159


def circle_area(radius):
    """Return the area of a circle."""
    return PI * radius ** 2


def circle_perimeter(radius):
    """Return the perimeter (circumference) of a circle."""
    return 2 * PI * radius


def rectangle_area(width, height):
    """Return the area of a rectangle."""
    return width * height


if __name__ == "__main__":
    # Runs only with `python geometry.py`, not when imported.
    print("Testing geometry module...")
    print("circle_area(1) =", circle_area(1))
    print("rectangle_area(2, 3) =", rectangle_area(2, 3))
