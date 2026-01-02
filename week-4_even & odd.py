n=int(input("enter range of numbers"))
even=0
odd=0
for i in range(1,n+1):
    if(i%2==0):
        even=even+1
    else:
        odd=odd+1
print("number of even numbers",even)
print("number of odd numbers",odd)
