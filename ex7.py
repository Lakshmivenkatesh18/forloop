#print the list of numbers
a=[]
print("Enter 10 numbers :")
for i in range(10):
    num=int(input("Enter num "+ str(i+1)))
    a.append(num)
print(a)
# find sum of all numbers
sum=0
for i in a:
    sum=sum+i
print("Sum of all numbers :",sum)
#find average of all numbers
b=sum/10
print("Average of all numbers :",b)