secret_code =13
access_key = 9
def bits(number, width=4):
    return format(number & ((1 << width) - 1), f"0{width}b")
print("================================")
print("my secret code bit scanner")
print("================================")
print("scret code:", secret_code, "binary:", bits(secret_code))
print("access key:", access_key, "binary:", bits(access_key))
print("part 1: bits and binary")
print("binary numbers use only 1 and 0")
print("secret code binary:", bits(secret_code))
print("access key binary:", bits(access_key))
and_result = secret_code & access_key
or_result = secret_code | access_key
print("part 2: AND and OR")
print("AND result:", and_result, "binary:", bits(and_result))
print("OR result:", or_result, "binary:", bits(or_result))
print("AND keeps only positions where both bits are 1")
print("OR keeps positions where atleast one bit is 1")
not_result = (~secret_code) & 0b1111
xor_result = secret_code ^ access_key
print("part 3: XOR and NOT")
print("NOT secret code within 4 bits:", not_result, "binary:", bits(not_result))
print("XOR result:", xor_result, "binary:", bits(xor_result))
print("XOR gives 1 when the compared bits are different")
left_shift = secret_code << 1
right_shift = secret_code << 1
print("left shift result:", left_shift, "binary:", bits(left_shift,5))
print("right shift result:", right_shift, "binary:", bits(right_shift))
print("left shift moves bits left, right shidt moves bits right.")
xor_check = secret_code ^ 1
print("part 5: odd or even with XOR")
print("secret code XOR 1:", xor_check)
if xor_check == secret_code - 1:
    print("secret code is odd because XOR with 1 reduced it by 1")
else:
    print("secret code is even because XOR with 1 increased it by 1")
    bit_count = secret_code.bit_count()
print("part 6: counting bits")
print("number of 1 bits in secret code:", bit_count)
print("================================")
print("secret code scan summary")
print("================================")
print("secret code:", secret_code, "binary:", bits(secret_code))
print("access key:", access_key, "binary:", bits(access_key))
print("AND:", and_result)
print("OR:", or_result)
print("Not within 4 bits:", not_result)
print("XOR:", xor_result)
print("left shift:", left_shift)
print("right shift:", right_shift)
print("1 bits count:", bit_count)
print("================================")