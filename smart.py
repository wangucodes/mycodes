switch_value = 45
def show_bits(number):
    return bin(number)[2:]
print("================================")
print("my smart switch bit monitor")
print("================================")
print("switch value:", switch_value)
print("binary form:", show_bits(switch_value))
binary_value = show_bits(switch_value)
set_bits = binary_value.count("1")
zero_bits = binary_value.count("0")
print("part 1: set bits and zero bits")
print("set bits/ ON switches:", set_bits)
print("zero bits /OFF switches:", zero_bits)
count = 0
temp = switch_value
while temp > 0:
    if temp & 1:
        temp = temp >> 1
print("part 2: counting set bits")
print("number of ON switches:", count)
position = 1
temp = switch_value
while temp > 0:
    if temp & 1:
        break
    position = position + 1
    temp = temp >> 1
print("part 3: the first set bit")
print("first ON switch is at position:", position)
print("part 4: building a bit mask")
for i in range(6):
    mask = 1 << i
    print("bit", i, "mask:", mask, "binary:", show_bits(mask))
switch_names = ["livivng room light", "fan", "air conditioner", "door lock", "garden light", "security camera"]
print("part 5: check if the nth bit is set")
for i in range(6):
    mask = 1 << i
    if switch_value & mask:
        print("bit", i, "-", switch_names[i], "is ON")
    else:
        print("bit", i, "-", switch_names[i], "is OFF")
print("================================")
print("smart switch summary")
print("================================")
print("switch value:", switch_value)
print("binary for:", show_bits(switch_value))
print("Total ON switches:", count)
print("First ON switch:", position)
print("================================")