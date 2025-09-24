my_tuple = ("A", "B", "C", "D", "E", "F","G", "H", "I", "J")
my_list = ["J", "I", "H", "G", "F", "E", "D", "C", "B", "A"]

print("tuple:", my_tuple)
print("list:", my_list)

print("3rd element of tuple:", my_tuple[2])
print("3rd element of list:", my_list[2])

import random
temp_tuple_list = list(my_tuple) 
random.shuffle(temp_tuple_list)
random.shuffle(my_list)

print("Tuple random order:", temp_tuple_list)
print("List random order:", my_list)

my_tuple = my_tuple + ("K",)
my_list.append("K")

print(my_tuple)
print(my_list)

my_tuple = my_tuple[1:]
my_list.pop(0)

print(my_tuple)
print(my_list)

my_tuple = tuple(x for x in my_tuple if x != "F")
my_list.remove("F")

print(my_tuple)
print(my_list)
