from bottles import calculate_total_kg


def test_exact_kilograms():
    assert calculate_total_kg(100, 20) == 2.0


def test_fractional_kilograms():
    assert calculate_total_kg(250, 18) == 4.5


def test_zero_bottles():
    assert calculate_total_kg(0, 25) == 0.0