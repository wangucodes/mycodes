print("===============================")
print("binary clue investigation")
print("===============================")
a = 7
b = 7
print("part 1: XOR identity and equality")
print("a =", a)
print("b =", b)
print("a ^ a =", a ^ a)
print("a ^ 0 =", a ^ 0)
if(a^b) == 0:
    print("both numbers are equal")
else:
    print("both numbers are different")
clues = [3,5,3,5,9]
xor_result = 0
for clue in clues:
    xor_result = xor_result ^clue 
print("part 2: XOR cancellalation")
print("clues:", clues)
print("Final XOR result:", xor_result)
print("repeated clues cancel out, so the remaining clue is:", xor_result)
numbers= [4,7,4,2,7,2,9]
odd_number= 9 
for number in numbers:
    odd_number = odd_number ^ number
print("part 3: one odd-occuring number")
print("numbers:", numbers)
print("odd-occuring number:", odd_number)
pair_numbers = [3,9,3,5,5,7]
xor_of_two = 0 
for number in pair_numbers:
    xor_of_two = xor_of_two ^ number
print("part 4: XOR of two odd-occuring numbers")
print("numbers:", pair_numbers)
print("XOR of two odd-occuring numbers:", xor_of_two)
rightmost_set_bit = xor_of_two & xor_of_two
first_odd = 0
second_odd = 0
for number in pair_numbers:
    if number & rightmost_set_bit:
        first_odd = first_odd ^ number
    else:
        second_odd = second_odd ^ number
print("part 5: splitting by rihtmost set bit")
print("rightmost set bit:", rightmost_set_bit)
print("first odd-occuring number:", first_odd)
print("second odd-occuring number:", second_odd)
print("===============================")
print("binary clue investigation summary")
print("===============================")
print("XOR identity: a ^ a= 0")
print("XOR eith zero: a ^ 0 = a")
print("XOR cancellation removes repeated pairs")
print("one odd-occurring number found: ", odd_number)
print("two odd-occurring numbers found:", first_odd, "and", second_odd)
print("===============================")