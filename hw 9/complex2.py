num2 = 5.39
def calculate(x, y):
    result = x + y * 2
    return result

# Main program
num1 = 10
num2 = 5.39
answer = calculate(num1, num2)

if answer > 15:
    print("Large")
else:
    print("Small")

# loops example
while num1 > 0:
    num1 = num1 - 1.1
    
for i in range(5):
    x = i * 2
