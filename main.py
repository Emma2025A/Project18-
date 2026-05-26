def square_it_out(start, end):
    # Create a list of square values for the given range
    # range(start, end + 1) ensures the end number is included
    squares = [i**2 for i in range(start, end + 1)]
    
    # Separate the odd and even square values
    even_squares = [s for s in squares if s % 2 == 0]
    odd_squares = [s for s in squares if s % 2 != 0]
    
    # Print the results
    print(f"All square values: {squares}")
    print(f"Even square values: {even_squares}")
    print(f"Odd square values: {odd_squares}")

# Example usage:
begin = int(input("Enter the beginning of the range: "))
finish = int(input("Enter the end of the range: "))

square_it_out(begin, finish)