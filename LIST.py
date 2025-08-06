#empty list creation
my_list = []
#appenfding elements to the list
my_list.append(10)
my_list.append(2)
my_list.append(30)
my_list.append(40)
#inserting 15 at the second position
my_list.insert(1, 15)
#extending my list with[50,60,70]
my_list.extend([50, 60, 70])
#removing the last element
my_list.pop()
#sorting my list in ascending order
my_list.sort()
#FINDDING AND PRINTING INDEX OF VALUE 30
index_of_30 = my_list.index(30)
print("Index of 30:", index_of_30)