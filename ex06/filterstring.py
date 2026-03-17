import sys


def check_input():
    """
        Function that assures that input is correct
        -First argument is string type
        -Second argument is integer type
        -Has no punctuation/forbidden characters or spaces besides " "
    """

    try:
        assert len(sys.argv) == 3
        text = sys.argv[1]
        number = int(sys.argv[2])
        forbidden_chars = [
            '!', '"', '#', '$', '%', '&', "'", '(',
            ')', '*', '+', ',', '-', '.', '/',
            ':', ';', '<', '=', '>', '?', '@', '[',
            '\\', ']', '^', '_', '`', '{', '|', '}', '~',
            '\t', '\n', '\r', '\x0b', '\x0c']

        assert not any(x in text for x in forbidden_chars), \
            "String cannot have punctuation or invisible characters"
        return text, number
    except (AssertionError, ValueError):
        print("AssertionError: the arguments are bad")
        return 1


def filterstring(S: str, N: int) -> list:
    """
        Function that:
        -Separates the string into a list and uses a lambda to see
            if each word is long enough
        -Uses list comprehension to create a \
            sorted list that have word length greater than N
    """

    words = S.split(" ")
    result = [x for x in words if (lambda word: len(word) > N)(x)]
    return result


def main() -> int:
    """
        Main function to call check_input and \
            print filtered list based on values S,N
    """
    try:
        result = check_input()
        if (result != 1):
            S, N = result
            print(filterstring(S, N))
        return 0
    except Exception:
        print("Error")
        return 1


if __name__ == "__main__":
    sys.exit(main())
