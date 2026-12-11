"""Program that uses the geometry and text_tools modules.

Run from this folder:  python main.py
"""
import geometry
from text_tools import reverse, is_palindrome, word_count


def main():
    r = 3
    print(f"Circle with radius {r}: area = {geometry.circle_area(r):.2f}, "
          f"perimeter = {geometry.circle_perimeter(r):.2f}")
    print(f"Rectangle 4 x 5: area = {geometry.rectangle_area(4, 5)}")

    word = "racecar"
    print(f"'{word}' reversed is '{reverse(word)}', palindrome? {is_palindrome(word)}")
    print("Words in sentence:", word_count("Python modules are easy to use"))


if __name__ == "__main__":
    main()
