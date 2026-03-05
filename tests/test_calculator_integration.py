from quick_calc.calculator import add, multiply, clear

def test_integration_user_flow_addition():
    # Simulate: "press 5", "+", "3", "="
    result = clear()
    result = add(5, 3)
    assert result == 8

def test_integration_clear_after_calculation_resets():
    # Simulate: "6 * 7 = 42", then "Clear" => 0
    result = multiply(6, 7)
    assert result == 42
    result = clear()
    assert result == 0.0