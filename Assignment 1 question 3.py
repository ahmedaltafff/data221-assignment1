def exponent(x,y):
    return x**y
pairs= ([5,2],[3,-1],[6,7],[9,2])
results= []
for x,y in pairs:
    if y >= 0:
        results.append(exponent(x,y))
print(results)