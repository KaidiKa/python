"""Solution to be tested."""


def students_study(time: int, coffee_needed: bool) -> bool:
    """
    Return True if students study in given circumstances.

    (19, False) -> True
    (1, True) -> False.
    """
    if not time or (not time and not coffee_needed):
        return False

    if 1 <= time <= 24:
        if 5 <= time <= 17 and coffee_needed:
            return True
        elif 18 <= time <= 24 and (coffee_needed or not coffee_needed):
            return True
        else:
            return False
    else:
        return False


def lottery(a: int, b: int, c: int) -> int:
    """
    Return Lottery victory result 10, 5, 1, or 0 according to input values.

    (5, 5, 5) -> 10
    (2, 2, 1) -> 0
    (2, 3, 1) -> 1
    """
    if a == b == c:
        if a == 5:
            return 10
        else:
            return 5
    elif b != a and c != a:
        return 1
    elif b == a or c == a:
        return 0


def fruit_order(small_baskets: int, big_baskets: int, ordered_amount: int) -> int:
    """
    Return number of small fruit baskets if it's possible to finish the order, otherwise return -1.

    (4, 1, 9) -> 4
    (3, 1, 10) -> -1
    """
    doable_kilos = small_baskets + big_baskets * 5

    if ordered_amount > doable_kilos or ordered_amount % 5 > small_baskets:
        return -1

    used_in_order_big = min(ordered_amount // 5, big_baskets)
    used_in_order_small = ordered_amount - used_in_order_big * 5

    return used_in_order_small
