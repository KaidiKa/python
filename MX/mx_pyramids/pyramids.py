"""Some cool pyramids."""


def create_simple_pyramid_left(height: int) -> str:
    """
    Create simple pyramid on the left side.

    Use recursion!

    create_simple_pyramid_left(4) => *
                                     **
                                     ***
                                     ****

    :param height: Pyramid height.
    :return: Pyramid.
    """
    if height == 0:
        return ""

    return create_simple_pyramid_left(height - 1) + '*' * height + '\n'


def create_simple_pyramid_right(height: int, current=1) -> str:
    """
    Create simple pyramid on the right side.

    Use recursion!

    create_simple_pyramid_right(4) =>   *
                                       **
                                      ***
                                     ****

    :param height: Pyramid height.
    :param current: Keeping track of current layer.
    :return: Pyramid.
    """
    if current > height:
        return ""

    return create_simple_pyramid_right(height, current + 1) + " " * (current - 1) + "*" * (height - current + 1) + '\n'


def create_number_pyramid_left(height: int, current=1) -> str:
    """
    Create left-aligned number pyramid.

    Use recursion!

    create_number_pyramid_left(4) => 1
                                     12
                                     123
                                     1234

    :param height: Pyramid height.
    :param current: Keeping track of current layer.
    :return: Pyramid.
    """
    if current > height:
        return ""

    return ''.join(str(i) for i in range(1, current + 1)) + '\n' + create_number_pyramid_left(height, current + 1)


def create_number_pyramid_right(height: int, current=1) -> str:
    """
    Create right-aligned number pyramid.

    Use recursion!

    create_number_pyramid_right(4) =>    1
                                        21
                                       321
                                      4321

    :param height: Pyramid height.
    :param current: Keeping track of current layer.
    :return: Pyramid.
    """
    if current > height:
        return ""

    spaces = " " * (height - current)
    return spaces + ''.join(str(i) for i in range(current, 0, -1)) + '\n' + create_number_pyramid_right(height,
                                                                                                        current + 1)


def create_number_pyramid_left_down(height: int, current=1) -> str:
    """
    Create left-aligned number pyramid upside-down.

    Use recursion!

    create_number_pyramid_left(4) => 4321
                                     321
                                     21
                                     1

    :param height: Pyramid height.
    :param current: Keeping track of current layer.
    :return: Pyramid.
    """
    if height == 0:
        return ""

    numbers = ''.join(str(i) for i in range(height, 0, -1))
    spaces = " " * (current - 1)
    return numbers + spaces + '\n' + create_number_pyramid_left_down(height - 1, current + 1)


def create_number_pyramid_right_down(height: int, current=1) -> str:
    """
    Create right-aligned number pyramid upside-down.

    Use recursion!

    create_number_pyramid_right(4) => 1234
                                       123
                                        12
                                         1

    :param height: Pyramid height.
    :param current: Keeping track of current layer.
    :return: Pyramid.
    """
    if height == 0:
        return ""
    lenght = height + 1
    numbers = ''.join(str(i) for i in range(1, lenght))
    spaces = " " * (current - 1)
    return spaces + numbers + '\n' + create_number_pyramid_right_down(height - 1, current + 1)


def create_regular_pyramid(height: int, current=1) -> str:
    """
    Create regular pyramid.

    Use recursion!

    create_regular_pyramid(4) =>    *
                                   ***
                                  *****
                                 *******

    :param height: Pyramid height.
    :param current: Keeping track of current layer.
    :return: Pyramid.
    """
    if current > height:
        return ""

    spaces = " " * (height - current)
    num_stars = 2 * current - 1
    pattern = '*' * num_stars

    return spaces + pattern + '\n' + create_regular_pyramid(height, current + 1)


def create_regular_pyramid_upside_down(height: int, current=1) -> str:
    """
    Create regular pyramid upside down.

    Use recursion!

    create_regular_pyramid_upside_down(4) => *******
                                              *****
                                               ***
                                                *

    :param height: Pyramid height.
    :param current: Keeping track of current layer.
    :return: Pyramid.
    """
    if current > height:
        return ""

    spaces = " " * (current - 1)
    pattern = '*' * (2 * (height - current) + 1)
    return spaces + pattern + '\n' + create_regular_pyramid_upside_down(height, current + 1)


def create_diamond(height: int, current=1) -> str:
    """
    Create diamond.

    Use recursion!

    create_diamond(4) =>    *
                           ***
                          *****
                         *******
                         *******
                          *****
                           ***
                            *

    :param height: Height of half of the diamond.
    :param current: Keeping track of current layer.
    :return: Diamond.
    """
    if current > height * 2:
        return ""

    mid_point = (height * 2 - 1) // 2
    spaces = " " * abs(mid_point - (current - 1))
    num_stars = height - abs(mid_point - (current - 1))
    pattern = '*' * (num_stars * 2 - 1)

    return spaces + pattern + '\n' + create_diamond(height, current + 1)


def create_empty_pyramid(height: int, current=1) -> str:
    """
    Create empty pyramid.

    Use recursion!

    create_empty_pyramid(4) =>    *
                                 * *
                                *   *
                               *******

    :param height: Pyramid height.
    :param current: Keeping track of current layer.
    :return: Pyramid.
    """
    if current > height:
        return ""

    spaces_left = " " * (height - current)
    spaces_right = " " * (2 * (current - 1))
    if current == 1 or current == height:
        pattern = '*' * (2 * current - 1)
    else:
        pattern = '*' + " " * (2 * (current - 1) - 1) + '*'

    return spaces_left + pattern + spaces_right + '\n' + create_empty_pyramid(height, current + 1)


print(create_simple_pyramid_left(4))
print(create_simple_pyramid_right(4))
print(create_number_pyramid_left(4))
print(create_number_pyramid_right(4))
print(create_number_pyramid_left_down(4))
print(create_number_pyramid_right_down(4))
print(create_regular_pyramid(4))
print(create_regular_pyramid_upside_down(4))
print(create_diamond(4))
print(create_empty_pyramid(4))
