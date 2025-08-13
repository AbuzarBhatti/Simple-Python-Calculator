def add(n1, n2):
    return n1 + n2

def subtract(n1, n2):
    return n1 - n2
    
def multiply(n1, n2):
    return n1 * n2
    
def divide(n1, n2):
    return n1 / n2
    
operations = {
    '+' : add,
    '-' : subtract,
    '*' : multiply,
    '/' : divide
}

should_continue = True

while should_continue == True:
    
    first_number = float(input("What's the first number? "))
    number_1 = first_number
    
    while should_continue == True:
    
        for symbol in operations:
            print(symbol)
        chosen_operation = input('Pick an operation : ')
        second_number = float(input("What's the next number? "))
        
        
        result = operations[chosen_operation](number_1, second_number)
        
        print(f"{number_1} {chosen_operation} {second_number} = {result}")
        number_1 = result
        should_continue = input(f"Type 'y' to continue calculating with {result}, or type 'n' to start a new calculation: ").lower()
        
        if should_continue == 'y':
            should_continue = True
        else:
            should_continue = True
            print('\n' * 30)
            break

