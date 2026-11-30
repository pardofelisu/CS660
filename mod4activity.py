import json
from functools import reduce
from pathlib import Path

catalog = Path(__file__).parent / 'catalog.json'
filename = Path(__file__).parent  / 'catalog.json'
#Part one: recursion with exception handling
#manage invalid inputs
class InvalidInputError(Exception):
    pass
class CatalogNotFoundError(Exception):
    pass
class DataProcessingError(Exception):
    pass
#process nested or structured data
def load_data(filename):
    try:
        with open(filename, 'r') as f:
            return json.load(f)
    except FileNotFoundError:
        raise CatalogNotFoundError("Catalog file not found.")
    except json.JSONDecodeError:
        raise DataProcessingError("Error processing catalog data.")
    
#navigate a nested data structure and output the innermost leaf data values

def navigate_nested_data(data):
    try:
        if not isinstance(data, (dict, list)):
            raise InvalidInputError("Warning: Invalid input. Expected a dictionary or list.")
    except InvalidInputError as e:
        print(f"Error: {e}")
        return
    try:
        if isinstance(data, dict):
            for key, value in data.items():
                navigate_nested_data(value)
    except InvalidInputError as e:
        print(f"Error: {e}")
        return
    except Exception as e:
        print(f"Unexpected error: {e}")
        return
    try:
        if isinstance(data, list):
            for item in data:
                navigate_nested_data(item)
    except InvalidInputError as e:
        print(f"Error: {e}")
        return
    else:
        print(data)  # Output the innermost leaf data values


#Part two: Functional constructs
#Apply anonymous functions (lambdas) to process data
def process_data(data):
    try:
        if not isinstance(data, list):
            raise InvalidInputError("Invalid input: data must be a list.")
    except InvalidInputError as e:
        print(f"Error: {e}")
        return
    try:
        # Example of using a lambda function to square each number in the list
        squared_data = list(map(lambda x: x**2, data))
        return squared_data
    except Exception as e:
        print(f"Unexpected error: {e}")
        return

#use higher order functions (map, filter, reduce) to process data
def filter_data(data, threshold):
    try:
        if not isinstance(data, list):
            raise InvalidInputError("Invalid input: data must be a list.")
    except InvalidInputError as e:
        print(f"Error: {e}")
        return
    try:
        # Example of using filter to get values greater than the threshold
        filtered_data = list(filter(lambda x: x > threshold, data))
        return filtered_data
    except Exception as e:
        print(f"Unexpected error: {e}")
        return

#write a function that accepts anther function as an argument and applies it to a list of data
def apply_function(data, func):
    try:
        if not isinstance(data, list):
            raise InvalidInputError("Invalid input: data must be a list.")
    except InvalidInputError as e:
        print(f"Error: {e}")
        return
    try:
        return list(map(func, data))
    except Exception as e:
        print(f"Unexpected error: {e}")
        return

def Main():
    try:
        data = load_data(catalog)
        print("Navigating nested data:")
        navigate_nested_data(data)
        
        # Example data for functional constructs
        example_data = [1, 2, 3, 4, 5]
        print("Processing data (squared):", process_data(example_data))
        print("Filtering data (greater than 3):", filter_data(example_data, 3))
        
        # Applying a custom function to the data
        custom_func = lambda x: x * 10
        print("Applying custom function (multiply by 10):", apply_function(example_data, custom_func))
    except CatalogNotFoundError as e:
        print(f"Error: {e}")
    except DataProcessingError as e:
        print(f"Error: {e}")
    except Exception as e:
        print(f"Unexpected error: {e}")

if __name__ == "__main__":
    Main()
    