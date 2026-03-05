# TESTING.md — Quick-Calc Testing Strategy

## 1. Overview
This project implements a simple calculator (“Quick-Calc”) and applies a multi-layer testing strategy.
The focus is correctness of core operations and preventing regressions through automated tests.

## 2. Testing Pyramid
- **Unit Tests (base):** Most tests validate each arithmetic function independently (add, subtract, multiply, divide, clear).
- **Integration Tests (middle):** A smaller set of tests simulates simple user flows (e.g., calculate result, then clear).
- **End-to-End Tests (top):** Not included because there is no full UI application; in a real product, E2E would test UI → logic → output.

## 3. Black-box vs White-box Testing
- **Unit tests** are closer to **white-box** testing because they directly exercise internal functions and branches (e.g., division by zero).
- **Integration tests** are closer to **black-box** testing because they validate behavior across combined steps (inputs → expected output) without checking internal implementation.

## 4. Functional vs Non-functional Testing
This project focuses on **functional testing**:
- Correct arithmetic results
- Division by zero handled safely (raises an error)
- Clear resets state to 0

Non-functional testing (performance, scalability, availability, security) is out of scope for this small calculator.

## 5. Regression Testing
This test suite supports **regression testing**. After any code change, running `python -m pytest` ensures previously working functionality remains correct.

## 6. Test Results Summary
| Test | Type | Status |
|---|---|---|
| test_add_two_integers | Unit | Pass |
| test_subtract_two_integers | Unit | Pass |
| test_multiply_two_integers | Unit | Pass |
| test_divide_two_integers | Unit | Pass |
| test_divide_by_zero_raises | Unit | Pass |
| test_negative_numbers | Unit | Pass |
| test_decimal_numbers | Unit | Pass |
| test_large_numbers | Unit | Pass |
| test_clear_returns_zero | Unit | Pass |
| test_integration_user_flow_addition | Integration | Pass |
| test_integration_clear_after_calculation_resets | Integration | Pass |