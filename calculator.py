import calc
def add(n1,n2):
    return n1 + n2

def subtract(n1,n2):
    return n1-n2

def multiply(n1,n2):
    return n1*n2

def divide(n1,n2):
    return n1/n2


# Add the functions to a dictionary as the values of the keys '+', '-' , '*' , '/'

operations  = {

    '+' : add ,
    '-' : subtract ,
    '*' : multiply ,
    '/' : divide ,
}

def calculator():

    print(calc.logo)
    should_continue = True
    first_number = float(input("Enter the first number: "))

    while should_continue:
    
        for symbol in operations:
            print(symbol)
        to = input("Enter the mathematical operator: ")

        second_number = float(input("Enter the second number: "))

        result = operations[to](first_number,second_number)

        print(f" {first_number} {to} {second_number} : {result}")


        want_to_continue = input(f"Do you want to continue working with the current result {result} ?\n").lower()

        if want_to_continue == 'yes':
            first_number = result
        
        else:
            should_continue == False
            print(" " *2000)
            calculator()    # or you could use 2 while loops 


calculator()
