
def add(a, b):
    return a + b


def greet(name):
    return f"Hello, {name}!"


if __name__ == "__main__":
    print("Jenkins CI Demo")
    print("2 + 3 =", add(2, 3))
    print(greet("Jenkins"))
    print("Updated version detected by Jenkins CI!")
