def calculate(hours):
    return hours * 500


if __name__ == "__main__":
    # We don't necessarily need to create a factory class and multiple classes for different pricing types.
    # We can just have a single function that calculates the pricing based on the input parameters until it needed.
    print(calculate(5))
