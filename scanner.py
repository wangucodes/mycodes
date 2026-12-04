print("================================")
print("power of a two scanner")
print("================================")
n = 16
print("part 1: the n & (n-1) trick")
print("n     =",n, "->", bin(n))
print("n-1     =", n-1, "->", bin(n-1))
print("n &(n-1)     =", n & (n-1), "=>", bin(n & (n - 1)))
print("this trick removes the rightmost set bit")
def is_power_of_2(num):
    return num > 0 and (num & (num - 1)) == 0
print("part 2: power of 2 check") 
numbers= [1,2,4,6,8,12,16,18,32]
for num in numbers:
    print(num, "->", bin(num),"->", is_power_of_2)
def is_power_of_4(num):
    if not is_power_of_2(num):
        return False
    position = 0
    while num > 1:
        num = num >> 1
        position = position + 1
    return position %2 == 0
print("part 3: check power of 4")
for num in numbers:
    print(num, "->", is_power_of_4(num))
    def is_power_of_8(num):
        if not is_power_of_2(num):
            return False
        position = 0
        while num > 1:
            num = num >> 1
            position = position + 1
        return position %3 == 0
print("part 4: power of 8 check")
for num in numbers:
    print(num, "->", is_power_of_8(num))
def binary_power(base, exponent):
    answer = 1
    while exponent > 0:
        if exponent & 1:
            answer = answer * base
        base = base * base
        exponent = exponent >> 1
    return answer
print("part 5: binary exponentiation")
print("2^5 =", binary_power(2,5))
print("3^4 =", binary_power(3,4))
print("5^3 =", binary_power(5,3))
print("================================")
print("power scanner summary")
print("================================")
print("power of 2: only one bit is set")
print("power of 4: set-bit position is even")
print("power of 8: set-bit position is divisible by 3")
print("binary exponention calculates powers quickly")
print("================================")