MyDictionary = {'Apple': 2, 'Banana': 4, 'Orange': 2, 'Kiwi': 2, 'Grapes': 4, 'Pineapple': 3}
print("Original Dictionary : "+str(MyDictionary))


k = 4

count = 0
for i in MyDictionary:
    if MyDictionary[i] == k:
        count = count+1

print("Frequency of", k ,"in dictionary is : ", count)