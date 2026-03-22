#get input from user
a=int(input("Enter a number :"))

#initilise sum
sum=0
print("Natural numbers are :")

# loop for print numbers and calculate  sum
for i in range(1,a+1):
    print(i,end=" ")
    sum=sum+i
    
#print sum
print("\nsum =",sum)
