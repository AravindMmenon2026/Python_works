number1 = int(input("enter number1"))

number2 =int(input("enter number 2"))

operation = input("enter operation(+,-,*,/)")
    
match operation:
       case "+":print(number1, "+" ,number2,"=",number1+number2)

       case "-":print(f"{number1} - {number2} = {number1 - number2}")

       case "*":print(f"{number1} * {number2} = {number1 * number2}")
       case "/":print(f"{number1} / {number2} = {number1 / number2}")
       case _:print("invalid")




       
       
       
                        