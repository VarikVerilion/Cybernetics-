operand = [1,2,3,4,5,6,7,8,9,10]
x = int(input("x: "))
y = int(input("y: "))
z = int(input("z: "))

transformation = {}
outputs = []

# apply transformation
for n in operand:
    n_dash = (n * x + y) / z
    print(f"{n} -> {n_dash}")
    transformation[n] = n_dash # dictionary to store transformation
    outputs.append(n_dash) # list to store outputs

# CLOSED?
closed = True
for out in outputs:
    if out not in operand:
        closed = False

if closed:
    print("Closed transformation")
else:
    print("Open transformation")

# ONE-TO-ONE OR MANY-TO-ONE?
value_count = {}

for out in outputs:
    value_count[out] = value_count.get(out, 0) + 1

many_to_one = False

for val in value_count.values():
    if val > 1:
        many_to_one = True

if many_to_one:
    print("Many-to-one transformation")
else:
    print("One-to-one transformation")




