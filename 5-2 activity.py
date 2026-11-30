#code that processes a list of integers by removing even numbers and squaring the remaining odd ones.
#solved three times, imperative, functional, and object-oriented programming paradigms.
#there are inline comments to explain how the solution reflects the core principles of each paradigm.

#imperative programming paradigm
#this function uses a for loop to iterate through the list of integers, 
#checks if each number is odd, and if so, squares it and adds it to a new list. 
# This reflects the imperative programming paradigm by explicitly stating the steps to achieve the desired outcome.
def imperative_processing(data):
    try:
        if not isinstance(data, list):
            raise InvalidInputError("Invalid input: data must be a list.")
    except InvalidInputError as e:
        print(f"Error: {e}")
        return
    try:
        # Remove even numbers and square the remaining odd ones
        result = []
        for num in data:
            if num % 2 != 0:  # Check if the number is odd
                result.append(num ** 2)  # Square the odd number and add to result
        return result
    except Exception as e:
        print(f"Unexpected error: {e}")
        return

#functional programming paradigm
#this function uses the filter() and map() functions to process the list of integers.
# The filter() function is used to remove even numbers, and the map() function is used to square the remaining odd numbers. 
# This reflects the functional programming paradigm by using higher-order functions
def functional_processing(data):
    try:
        if not isinstance(data, list):
            raise InvalidInputError("Invalid input: data must be a list.")
    except InvalidInputError as e:
        print(f"Error: {e}")
        return
    try:
        # Use filter to remove even numbers and map to square the remaining odd ones
        result = list(map(lambda x: x ** 2, filter(lambda x: x % 2 != 0, data)))
        return result
    except Exception as e:
        print(f"Unexpected error: {e}")
        return

#object-oriented programming paradigm
#this class encapsulates the data and the methods to process it.
# The remove_even_numbers() method removes even numbers from the data,
#  and the square_numbers() method squares the remaining odd numbers.
# This reflects the object-oriented programming paradigm by encapsulating data and behavior within a class.
class DataProcessor:
    def __init__(self, data):
        self.data = data

    def remove_even_numbers(self):
        try:
            if not isinstance(self.data, list):
                raise InvalidInputError("Invalid input: data must be a list.")
        except InvalidInputError as e:
            print(f"Error: {e}")
            return
        try:
            self.data = [num for num in self.data if num % 2 != 0]  # Keep only odd numbers
        except Exception as e:
            print(f"Unexpected error: {e}")
            return

    def square_numbers(self):
        try:
            self.data = [num ** 2 for num in self.data]  # Square the remaining numbers
        except Exception as e:
            print(f"Unexpected error: {e}")
            return

    def process(self):
        self.remove_even_numbers()
        self.square_numbers()
        return self.data

def main():
    try:
        data = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]  # Example input data
        print("Imperative Processing Result:", imperative_processing(data))
        print("Functional Processing Result:", functional_processing(data))
        
        processor = DataProcessor(data)
        print("Object-Oriented Processing Result:", processor.process())
    except Exception as e:
        print(f"Unexpected error in main: {e}")

if __name__ == "__main__":
    main()