import sys


def ft_filter(function, iterable) -> filter:
    """
        filter(function or None, iterable) --> filter object

        Return an iterator yielding those \
            items of iterable for which function(item)
        is true. If function is None, return the items that are true.
    """

    try:
        assert hasattr(iterable, '__iter__'), "The second parameter \
            must be an iterable of type list|set|tuple"
        assert function is None or callable(function), \
            "The first parameter must be a function \
                that returns an iterable or must be set to None"
        if function is None:
            result = [x for x in iterable if x]
        else:
            result = [x for x in iterable if function(x)]

        return iter(result)
    except AssertionError as error:
        print(error)
        return None


def main() -> int:
    try:
        result = ft_filter(None, [0, 1, "", "hello", None])
        print(list(result))

        result2 = ft_filter(lambda x: x > 2, [1, 2, 3, 4])
        print(list(result2))
        print(ft_filter.__doc__)
        return 0
    except Exception:
        return 1


if __name__ == "__main__":
    sys.exit(main())
