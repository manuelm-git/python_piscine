import sys


def check_input():
    """
        Function that assures that input is correct
        -First argument is string type
        -Second argument is integer type
        -Has no punctuation/forbidden characters or spaces besides " "
    """

    try:
        assert len(sys.argv) == 3, \
            "The program MUST recieve exactly 2 arguments\nSyntax:\n\
                ---->def filterstring(S:str,N:int)"
        text = str(sys.argv[1])
        number = int(sys.argv[2])
        assert isinstance(number, int), "The second argument must be integer"
        forbidden_chars = [
            '!', '"', '#', '$', '%', '&', "'", '(',
            ')', '*', '+', ',', '-', '.', '/',
            ':', ';', '<', '=', '>', '?', '@', '[',
            '\\', ']', '^', '_', '`', '{', '|', '}', '~',
            '\t', '\n', '\r', '\x0b', '\x0c']

        assert not any(x in text for x in forbidden_chars), \
            "String cannot have punctuation or invisible characters"
        return text, number
    except AssertionError as error:
        print(error)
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


def main():
    """
        Main function to call check_input and \
            print filtered list based on values S,N
    """

    S, N = check_input()
    print(filterstring(S, N))
    return 0


if __name__ == "__main__":
    main()
