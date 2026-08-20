n=int(input("enter the numbers of elements in list:"))
number=[]
for i in range(n):
 num=int(input(f"enter the elements{i+1}:"))
 number.append(num)
even_numbers=[]
for num in number:
 if num%2==0:
  even_numbers.append(num)
print("the original list:",number)
print("the even numbers:",even_numbers)