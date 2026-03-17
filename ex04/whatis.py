import sys


def whatis(argv) -> int:

    if len(argv) > 2:
        print("AssertionError: more than one argument is provided")
        return 1
    elif len(argv) == 1:
        return 0
    try:
        n = int(argv[1])
    except ValueError:
        print("AssertionError: argument is not an integer")
        return 1
    if (n % 2 == 0):
        print('I\'m Even.')
    elif (n % 2 != 0):
        print('I\'m Odd.')
    return 0


if __name__ == "__main__":
    sys.exit(whatis(sys.argv))
