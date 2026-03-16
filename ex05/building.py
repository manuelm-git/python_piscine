import sys


def counter(argv) -> int:
    """
        Counter of type characters that prints the amount of:
        -Upper characters
        -Lower characters
        -Punctuation characters
        -Spaces
        -Digits
        function must be given a text argument or nothing \
            so it can read from stdin
        Ctrl+D to stop reading
    """
    try:
        n = len(argv)
        assert n < 3, "AssertionError: More than one argument is provided"
        if n == 2:
            text = argv[1]
        elif n == 1:
            print('What is the text to count?')
            try:
                text = sys.stdin.read()
            except Exception:
                print('No text to count from')
                return 1
        uppers = 0
        lowers = 0
        punctuation = 0
        spaces = 0
        digits = 0
        for x in text:
            if 'A' <= x <= 'Z':
                uppers += 1
            elif 'a' <= x <= 'z':
                lowers += 1
            elif '0' <= x <= '9':
                digits += 1
            elif x in ('!', '?', '.', ','):
                punctuation += 1
            elif x.isspace():
                spaces += 1
        print('\nThe text contains', len(text), 'characters:')
        print(uppers, 'upper letters')
        print(lowers, 'lower letters')
        print(punctuation, 'punctuation marks')
        print(spaces, 'spaces')
        print(digits, 'digits')
    except AssertionError as error:
        print(error)
        return 1

    return 0


def main():
    """
        Main to call counter()
    """
    counter(sys.argv)
    return 0


if __name__ == "__main__":
    main()
