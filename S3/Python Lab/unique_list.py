n=int(input("enter the number of list:"))
my_list=[]
for i in range(n):
    elements=int(input(f"enter the element{i+1}:"))
    my_list.append(elements)
unique_elements=[]
for item in my_list:
    if item in my_list:
        unique_elements.append(item)
print("original list",my_list)
print("unique elements:",unique_elements)