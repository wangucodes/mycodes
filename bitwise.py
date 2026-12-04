print("=============================")
print("bitwise swap challenge")
print("=============================")
a = 56
b = 12
print("part 1: swap without a third variable")
print("before swap:")
print("a =", a)
print("b =", b)
a = a + b
b = a - b
a = a - b
print("after swap:")
print("a =", a)
print("b =", b)
x =45
y =15
print(" part 2: XOR swap")
print("x =", x)
print("y =", y)
x = x ^ y
y = x ^ y
x = x ^ y
print("after XOR swap:")
print("x =", x)
print("y =", y)
number = 3
print("part 3: left shift doubles the number")
print("original number:", number)
print(number, "<< 1 =", number << 1)
print(number, "<< 2 =", number << 2)
print(number, "<< 3 =", number << 3)
print(number, "<< 4 =", number << 4)
print("each left shift multiplies the number by 2")
num1 = -10
num2 = 5
print("part 4: XOR for sign detection")
print("num1 :", num1)
print("num2 :", num2)
if (num1 < 0) ^ (num2 < 0):
    print("the numbers have different signs")
else:
    print("the numbers have the same sign")

dividend = 25
divisor = 4
quotient = 0
remainder  = dividend 
while remainder >= divisor:
    remainder = remainder - divisor
    quotient = quotient + 1
print("part 5: divide without /")
print("Dividend:", dividend)
print("Divisor:", divisor)
print("Quotient:", quotient)
print("Remainder:", remainder)
print("=============================")
print("bitwise swap challenge summary")
print("=============================")
print("swap without third variables uses addition and subtraction")
print("XOR swap uses the ^ operator to swap values")
print("left shift doubles a number")
print("XOR can help detect different signs")
print("Division can be done using subtraction")
print("=============================")