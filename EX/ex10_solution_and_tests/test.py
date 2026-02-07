"""Test cases for solution."""
from solution import students_study
from solution import lottery
from solution import fruit_order


def test_students_study_false_info():
    """
    The one with false inputs.

    During the day, students study when there is coffee.
    This case represents the time period of a day and coffee is present.
    Expected result: False.
    """
    assert students_study(0, True) is False
    assert students_study(0, False) is False
    assert students_study(25, True) is False
    assert students_study(25, False) is False


def test_students_study_during_day():
    """
    The one with the coffee at noon.

    During the day, students study when there is coffee.
    This case represents the time period of a day and coffee is present.
    Expected result: True.
    """
    assert students_study(12, True) is True


def test_student_study_night_coffee_true():
    """
    The one with the coffee at night.

    During the day, students study when there is coffee.
    This case represents the time period of a day and coffee is present.
    Expected result: False.
    """
    assert students_study(3, True) is False


def test_student_study_night_coffee_false():
    """
    The one with the coffee at night.

    During the day, students study when there is coffee.
    This case represents the time period of a day and coffee is present.
    Expected result: False.
    """
    assert students_study(3, False) is False


def test_student_study_day_coffee_true():
    """
    The one with the coffee at noon.

    During the day, students study when there is coffee.
    This case represents the time period of a day and coffee is present.
    Expected result: True.
    """
    assert students_study(14, True) is True


def test_student_study_day_coffee_false():
    """
    The one with the coffee at noon.

    During the day, students study when there is coffee.
    This case represents the time period of a day and coffee is present.
    Expected result: False.
    """
    assert students_study(14, False) is False


def test_student_study_evening_coffee_false():
    """
    The one with the coffee in the evening.

    During the day, students study when there is coffee.
    This case represents the time period of a day and coffee is present.
    Expected result: True.
    """
    assert students_study(19, False) is True


def test_student_study_evening_coffee_true():
    """
    The one with the coffee in the evening.

    During the day, students study when there is coffee.
    This case represents the time period of a day and coffee is present.
    Expected result: True.
    """
    assert students_study(20, True) is True


def test_student_study_evening_edge_case_coffee_true():
    """
    The one with the coffee in the evening.

    During the day, students study when there is coffee.
    This case represents the time period of a day and coffee is present.
    Expected result: True.
    """
    assert students_study(18, True) is True
    assert students_study(24, True) is True


def test_student_study_evening_edge_case_coffee_false():
    """
    The one with the coffee in the evening.

    During the day, students study when there is coffee.
    This case represents the time period of a day and coffee is present.
    Expected result: True.
    """
    assert students_study(18, False) is True
    assert students_study(24, False) is True


def test_student_study_night_edge_case_coffee_true():
    """
    The one with the coffee at night.

    During the day, students study when there is coffee.
    This case represents the time period of a day and coffee is present.
    Expected result: False.
    """
    assert students_study(1, True) is False
    assert students_study(4, True) is False


def test_student_study_night_edge_case_coffee_false():
    """
    The one with the coffee at night.

    During the day, students study when there is coffee.
    This case represents the time period of a day and coffee is present.
    Expected result: False.
    """
    assert students_study(1, False) is False
    assert students_study(4, False) is False


def test_student_study_day_edge_case_coffee_true():
    """
    The one with the coffee at noon.

    During the day, students study when there is coffee.
    This case represents the time period of a day and coffee is present.
    Expected result: True.
    """
    assert students_study(5, True) is True
    assert students_study(17, True) is True


def test_student_study_day_edge_case_coffee_false():
    """
    The one with the coffee at noon.

    During the day, students study when there is coffee.
    This case represents the time period of a day and coffee is present.
    Expected result: False.
    """
    assert students_study(5, False) is False
    assert students_study(17, False) is False


def test_lottery_all_fives():
    """
    Test the 'lottery' function with all parameters set to 5.

    Expected Result: 10
    """
    assert lottery(5, 5, 5) == 10


def test_lottery_all_same_positive():
    """
    Test the 'lottery' function with all positive parameters being the same.

    Expected Result: 5
    """
    assert lottery(3, 3, 3) == 5


def test_lottery_all_same_negative():
    """
    Test the 'lottery' function with all negative parameters being the same.

    Expected Result: 5
    """
    assert lottery(-2, -2, -2) == 5


def test_lottery_all_same_zero():
    """
    Test the 'lottery' function with all parameters being 0.

    Expected Result: 5
    """
    assert lottery(0, 0, 0) == 5


def test_lottery_a_b_same_c_diff():
    """
    Test the 'lottery' function with the first two parameters being the same and the third different.

    Expected Result: 0
    """
    assert lottery(3, 3, 5) == 0


def test_lottery_a_c_same_b_diff():
    """
    Test the 'lottery' function with the first and third parameters being the same and the second different.

    Expected Result: 0
    """
    assert lottery(5, 8, 5) == 0


def test_lottery__b_c_same_a_diff():
    """
    Test the 'lottery' function with the second and third parameters being the same and the first different.

    Expected Result: 1
    """
    assert lottery(4, 5, 5) == 1


def test_lottery_all_diff():
    """
    Test the 'lottery' function with all parameters being different.

    Expected Result: 1
    """
    assert lottery(4, 8, 2) == 1


def test_fruit_order_all_zero():
    """Test case: All parameters are zero."""
    assert fruit_order(0, 0, 0) == 0


def test_fruit_order_zero_amount_zero_small():
    """Test case: Ordered amount is zero, but there is a non-zero amount of small baskets."""
    assert fruit_order(0, 1, 0) == 0


def test_fruit_order_zero_amount_zero_big():
    """Test case: Ordered amount is zero, but there is a non-zero amount of big baskets."""
    assert fruit_order(1, 0, 0) == 0


def test_fruit_order_zero_amount_others_not_zero():
    """Test case: Ordered amount is zero, but there are non-zero amounts of both small and big baskets."""
    assert fruit_order(3, 2, 0) == 0


def test_fruit_order_only_big_exact_match():
    """Test case: Only big baskets are used, and there is an exact match for the ordered amount."""
    assert fruit_order(0, 1, 5) == 0


def test_fruit_order_only_big_not_enough_but_multiple_of_5():
    """Test case: Only big baskets are used, but the available big baskets are not enough for the ordered amount."""
    assert fruit_order(0, 3, 20) == -1


def test_fruit_order_only_big_not_enough():
    """Test case: Only big baskets are used, but the available big baskets are not enough for the ordered amount."""
    assert fruit_order(0, 1, 6) == -1


def test_fruit_order_only_big_more_than_required_match():
    """Test case: Only big baskets are used, and there are more big baskets than required to meet the ordered amount."""
    assert fruit_order(0, 2, 5) == 0


def test_fruit_order_only_big_more_than_required_no_match():
    """Test case: Only big baskets are used, and there are more big baskets, but not enough for ordered amount."""
    assert fruit_order(0, 2, 7) == -1


def test_fruit_order_only_small_match_more_than_5_smalls():
    """Test case: Only small baskets are used(more than 5), and there is an exact match for the ordered amount."""
    assert fruit_order(6, 0, 6) == 6


def test_fruit_order_only_small_not_enough_more_than_5_smalls():
    """Test case: Only small baskets are used(more than 5), but the available small baskets are not enough."""
    assert fruit_order(6, 0, 7) == -1


def test_fruit_order_only_small_exact_match():
    """Test case: Only small baskets are used, and there is an exact match for the ordered amount."""
    assert fruit_order(4, 1, 4) == 4


def test_fruit_order_only_small_not_enough():
    """Test case: Only small baskets are used, but the available small baskets are not enough for the ordered amount."""
    assert fruit_order(3, 1, 4) == -1


def test_fruit_order_only_small_more_than_required():
    """Test case: Only small baskets are used, and there are more small baskets than required."""
    assert fruit_order(12, 0, 7) == 7


def test_fruit_order_match_with_more_than_5_smalls():
    """Test case: Both small and big baskets are used, and there is an exact match for the ordered amount."""
    assert fruit_order(4, 1, 9) == 4


def test_fruit_order_all_positive_exact_match():
    """Test case: Both small and big baskets are used, and there is an exact match for the ordered amount."""
    assert fruit_order(3, 2, 17) == -1


def test_fruit_order_use_all_smalls_some_bigs():
    """Test case: Both small and big baskets are used, and there is an exact match using all smalls and some bigs."""
    assert fruit_order(4, 2, 9) == 4


def test_fruit_order_use_some_smalls_all_bigs():
    """Test case: Both small and big baskets are used, but the available small baskets are not enough."""
    assert fruit_order(7, 4, 25) == 5


def test_fruit_order_use_some_smalls_some_bigs():
    """Test case: Both small and big baskets are used, and there is an exact match using some smalls and some bigs."""
    assert fruit_order(3, 3, 12) == 2


def test_fruit_order_not_enough():
    """Test case: There are no baskets, and the ordered amount is not zero."""
    assert fruit_order(0, 0, 10) == -1


def test_fruit_order_enough_bigs_not_enough_smalls():
    """Test case: There are enough big baskets, but not enough small baskets for the ordered amount."""
    assert fruit_order(3, 1, 9) == -1


def test_fruit_order_not_enough_with_more_than_5_smalls():
    """Test case: There are not enough baskets, and the ordered amount requires more than 5 smalls."""
    assert fruit_order(7, 0, 10) == -1
    assert fruit_order(6, 10, 58) == -1


def test_fruit_order_match_more_than_5_smalls():
    """Test case: There are enough baskets and are left over even."""
    assert fruit_order(6, 0, 5) == 5


def test_fruit_order_enough_bigs_not_enough_smalls_large_numbers():
    """Test case: There are enough big baskets, but not enough small baskets for large ordered amount."""
    assert fruit_order(3, 300, 1600) == -1
    assert fruit_order(0, 150, 1000) == -1
    assert fruit_order(1, 500, 3100) == -1
    assert fruit_order(9, 105, 535) == -1
    assert fruit_order(2, 345, 1730) == -1
    assert fruit_order(3, 110, 524) == -1


def test_fruit_order_match_large_numbers():
    """Test case: Both small and big baskets are used, and there is a match."""
    assert fruit_order(200, 350, 1950) == 200
    assert fruit_order(100, 500, 2600) == 100
    assert fruit_order(10, 105, 535) == 10
