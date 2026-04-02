def calculate_pi(iterations=10000):
    """Calculate pi using the Leibniz formula."""
    pi = 0.0
    sign = 1.0
    for i in range(iterations):
        pi += sign / (2 * i + 1)
        sign = -sign
    return pi * 4


if __name__ == "__main__":
    pi_approx = calculate_pi(100000)
    print(f"Approximation of pi after 100,000 iterations: {pi_approx}")
