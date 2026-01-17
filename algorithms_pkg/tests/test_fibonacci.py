from algorithms_pkg.algorithms.fibonacci import fibonacci

def test_fibonacci():
    assert fibonacci(4) == 3
    assert fibonacci(12) == 144
    assert fibonacci(25) == 75025
