threshold = 100
product = 1
current_number = 1

while product <= threshold:
     current_number += 1
     product *= current_number
print("Final product is ", + product )
print ("The integer that caused the product to exceed the threshold is " ,+ current_number)