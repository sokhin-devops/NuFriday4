"""String helper functions (Lesson 8 module example)."""


def reverse(text):
    """Return the text reversed."""
    return text[::-1]


def is_palindrome(text):
    """Return True if text reads the same forwards and backwards (ignores case and spaces)."""
    cleaned = text.replace(" ", "").lower()
    return cleaned == cleaned[::-1]


def word_count(text):
    """Return the number of words in text."""
    return len(text.split())


if __name__ == "__main__":
    print(reverse("module"))
    print(is_palindrome("Never odd or even"))
    print(word_count("modules make code reusable"))
