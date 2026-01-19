def addition(a, b):
    return a + b

def substraction(a, b):
    return a - b

def multiplication(a, b):
    return a * b


def main():
    x = int(input("Skriv första talet: "))
    y = int(input("Skriv andra talet: "))
     
    sum_result = addition(x, y)
    sub_result = substraction(x, y)
    mul_result = multiplication(x, y)

    print("Addition:", sum_result)
    print("Subtraction:", sub_result)
    print("multiplication:", mul_result) 
    
main()    