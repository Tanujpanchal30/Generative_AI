num1 = int(input("Enter a number1:"))
num2 = int(input("Enter a number2:"))
task = input("Enter a symbol of operation that you want to perform:")
if task=='+':
    print("Addition =",num1 + num2)
elif task=='-':
    print("Subtraction =",num1 - num2)
elif task=='*':
    print("Multiplication =",num1 * num2)
elif task=='/':
    print("Division =",num1 / num2)
else:
    print("Enter valid operation symbol")
