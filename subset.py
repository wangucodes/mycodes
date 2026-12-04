items = ["A", "B", "C"]
n = len(items)
total_subsets = 2 ** n
print("================================")
print("binary subset builder")
print("================================")
print("items:", items)
print("number of items:", n)
print("Total subsets: 2 ^", n, "=", total_subsets)
print("paert 1: power set")
print("For", n, "items, we can create", total_subsets, "subsets")
print("part 2: binary mask table")
mask = 0
while mask < total_subsets:
    bit2 = (mask>>2) & 1
    bit1 = (mask>>1) & 1
    bit0 = mask & 1
    print("Mask", mask, "->[C][B][A]=", bit2, bit1, bit0)
    mask = mask + 1
print("part 3: bit probe")
sample_mask = 5
print("sample mask:", sample_mask)
print("binary:", bin(sample_mask))
j = 0
while j < n:
    probe = 1<<j
    if sample_mask & probe:
        print("bit", j, "is set, no item", items[j], "is selected")
    else:
        print("bit", j, "is not set, so item", items[j], "is not selected")
    j = j + 1
print("part 4: all subjects")
mask = 0
while mask < total_subsets:
    subset = []
    j = 0
    while j < n:
        probe = 1 << j
        if mask & probe:
            subset.append(items[j])
        j = j + 1
        print("Mask", mask, "->", subset)
        mask = mask + 1
def bit_difference(a,b):
    difference_count = 0
    while a > 0 or b > 0:
        last_bit_a= a & 1
        last_bit_b = b & 1
        if last_bit_a !=last_bit_b:
            difference_count = difference_count + 1
        a = a >> 1
        b = b >> 1
    return difference_count
print("part 5: bit difference")
print("difference between 12 and 15:", bit_difference(12,15))
print("12 = ", bin(12), "15=", bin(15))
print("difference between 21 and 21:", bit_difference(21,24))
print("21 =", bin(21), "24 =", bin(24))
print("difference between 8 and 8:", bit_difference(8,8))
print("8 =", bin(8), "8 =", bin(8))
print("================================")
print("binary subset buider summary")
print("================================")
print("power set:all possible subsets of a set.")
print("binary mask: a number that selects items using bits")
print("bit probe: uses 1 << j to check a specific bit")
print("two loops: one loop for masks, one loop for items")
print("bit difference: counts different bit positions")
print("================================")