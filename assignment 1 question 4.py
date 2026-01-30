from random import random

values = [random() for i in range(20)]
x= random()

values.sort()
indices=[]
for i in range(len(values)):
    if values[i] >= x:
        indices.append(i)
print("sorted values: ", values)
print("X=", x)

if len(indices) >0:
    print("First matching index:", indices[0])
else:
    print("No value is greater than or equal to x")