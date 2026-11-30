"""Annotated companion to lexical.py. Run with Python 3.

Intentional type errors are caught so every demonstration can run.
Dynamic scope is explicitly simulated; Python itself remains lexically scoped.
"""
from contextlib import contextmanager


def typing_demo():
    x = 10
    x = "ten"  # Legal rebinding: names do not have fixed declared types.
    print("Legal rebinding:", x)

    def broken_addition():
        x = 10
        return x + "20"  # int + str has no supported addition operation.

    def broken_counter():
        count = "0"  # A string cannot be incremented by an integer.

        def increment():
            nonlocal count  # Resolves count in broken_counter's lexical scope.
            count += 1  # TypeError occurs when this statement executes.
            return count

        return increment()

    for name, operation in [("Mixed addition", broken_addition),
                            ("String counter", broken_counter)]:
        try:
            operation()
        except TypeError as error:
            print(f"{name}: {type(error).__name__}: {error}")

    print("Correct numeric addition:", 10 + int("20"))  # 30
    print("Correct text concatenation:", str(10) + "20")  # 1020
    count = 0  # Correct the counter's initial value to an integer.

    def increment():
        nonlocal count
        count += 1  # Both operands are integers.
        return count

    print("Correct counter:", increment(), increment())  # 1 2


def lexical_examples():
    def example_1():
        x = "outer"

        def inner():
            print(f"Inner sees: {x}")  # No local x; use enclosing x.

        inner()
        print(f"Outer has: {x}")

    def example_2():
        x = 10

        def middle():
            x = 20  # Shadows example_2's x without modifying it.

            def inner():
                print(f"Inner sees: {x}")  # Nearest lexical binding is 20.

            inner()
            print(f"Middle has: {x}")

        middle()
        print(f"Outer has: {x}")  # Still 10.

    def example_3():
        count = 0

        def increment():
            nonlocal count  # Update the existing enclosing binding.
            count += 1
            return count

        def get_counter():
            def counter():
                return increment()  # Resolves lexically to sibling closure.
            return counter

        my_counter = get_counter()
        print(my_counter())  # Shared count becomes 1.
        print(my_counter())  # Same binding becomes 2.
        print(count)  # 2.

    def example_4():
        name = "global"  # Label only: this is local to example_4.

        def outer():
            name = "outer"  # Separate binding in outer.

            def inner():
                name = "inner"  # Separate binding in inner.
                print(f"Inner: {name}")

            inner()
            print(f"Outer: {name}")

        outer()
        print(f"Global: {name}")  # Original label retained for comparison.

    for number, example in enumerate(
            [example_1, example_2, example_3, example_4], start=1):
        print(f"Example {number}:")
        example()


def lexical_caller_comparison():
    x = 10

    def inner():
        return x  # Defined here: resolves to 10, regardless of caller.

    def middle():
        x = 20  # This caller's x is not in inner's lexical scope.
        return inner()

    print("Lexical direct:", inner())  # 10.
    print("Lexical through middle:", middle())  # 10.


class DynamicScope:
    """Explicit stack of active bindings for a single-threaded simulation."""

    def __init__(self):
        self.frames = []

    @contextmanager
    def bind(self, **bindings):
        self.frames.append(bindings)  # Enter a simulated caller scope.
        try:
            yield
        finally:
            self.frames.pop()  # Restore the environment even after an error.

    def lookup(self, name):
        for frame in reversed(self.frames):  # Most recent active scope first.
            if name in frame:
                return frame[name]
        raise NameError(f"No active binding for {name!r}")


def dynamic_caller_comparison():
    scope = DynamicScope()

    def inner():
        return scope.lookup("x")  # Explicit lookup replaces normal name lookup.

    def middle():
        with scope.bind(x=20):  # Active caller supplies the nearest binding.
            return inner()  # Dynamic lookup finds 20.

    with scope.bind(x=10):
        print("Dynamic direct:", inner())  # Stack [10]: resolves to 10.
        print("Dynamic through middle:", middle())  # Stack [10, 20]: 20.
        print("Dynamic after middle:", inner())  # Stack restored to [10]: 10.


if __name__ == "__main__":
    print("TYPING")
    typing_demo()
    print("\nORIGINAL LEXICAL EXAMPLES (ANNOTATED)")
    lexical_examples()
    print("\nSAME-CALLER COMPARISON")
    lexical_caller_comparison()
    dynamic_caller_comparison()
    print("yay")
