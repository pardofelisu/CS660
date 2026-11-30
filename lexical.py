def example_1():
    x = "outer"
    
    def inner():
        print(f"Inner sees: {x}")
    
    inner()
    print(f"Outer has: {x}")

def example_2():
    x = 10
    
    def middle():
        x = 20
        
        def inner():
            print(f"Inner sees: {x}")
        
        inner()
        print(f"Middle has: {x}")
    
    middle()
    print(f"Outer has: {x}")

def example_3():
    count = 0
    
    def increment():
        nonlocal count
        count += 1
        return count
    
    def get_counter():
        def counter():
            return increment()
        return counter
    
    my_counter = get_counter()
    print(my_counter())
    print(my_counter())
    print(count)

def example_4():
    name = "global"
    
    def outer():
        name = "outer"
        
        def inner():
            name = "inner"
            print(f"Inner: {name}")
        
        inner()
        print(f"Outer: {name}")
    
    outer()
    print(f"Global: {name}")

if __name__ == "__main__":
    print("Example 1:")
    example_1()
    
    print("\nExample 2:")
    example_2()
    
    print("\nExample 3:")
    example_3()
    
    print("\nExample 4:")
    example_4()