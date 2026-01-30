def percentageDictionary(numbers):
    result = {}
    total = len(numbers)
    unique_values = sorted(set(numbers))

    for value in unique_values:
        count = 0
        for num in numbers:
            if num <= value:
                count +=1
        percentage  = (count/total) * 100
        result[value] = percentage
    return result
numbers = [3,2,1,4,2]
print(percentageDictionary(numbers))