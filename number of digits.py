n=int(input("enter your number"))
if n==0:
    digits=1
else:
    digits=0
    while n>0:
        digits+=1
        n//10
print(digits)
   
    
