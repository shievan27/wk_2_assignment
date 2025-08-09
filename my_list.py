# creating an empty list
my_list =[]

#adding values in the list
my_list.append(10),
my_list.append(20),
my_list.append(30),
my_list.append(40)

#inserting a value
my_list.insert(1,15)

#extending the list
list2 = [50, 60, 70],
my_list.extend(*list2)

#removing the last element
my_list.pop()

#sorting the list in ascending order
my_list.sort()

#finding and printimg the index of a number
index = my_list.index(30)


# results
print("index of 30:", index)
print(my_list)