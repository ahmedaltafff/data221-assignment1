def build_dictionary(strings):
    result = {}
    for word in strings:
        length = len(word)

        if length % 2 == 0:
            parity = "even"
        else :
            parity = "odd"
        result[word]= {
             "length": length,
             "parity": parity
        }
    return result
words= ["data" , "science"]
print (build_dictionary(words))


