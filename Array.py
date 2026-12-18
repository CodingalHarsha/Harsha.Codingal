import array as arr

Array_num = arr.array('i',[1,2,3,4,3,3,4,5,3])
print("Original Array : "+str(Array_num))

print("Number of Occurences of 3 in this Array is : "+str(Array_num.count(3)))


Array_num.reverse()
print("Reversed Array is : ",Array_num)