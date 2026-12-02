1 Program
# Factorial using For Loop

num=int(input("Enter Number : "))
fact=1
for i in range(1,num+1):
    fact=fact*i
print("Factorial =",fact)

2 Factorial using While Loop
num=int(input("Enter Number : "))
fact=1
i=1
while i<=num:
    fact=fact*i
    i=i+1
print("Factorial =",fact)

3 Demonstration of break
for i in range(1,11):
    if i==6:
        break
    print(i)

4 Demonstration of continue
for i in range(1,11):
    if i==6:
        continue
    print(i)

5 Demonstration of pass
for i in range(5):
    pass
print("Loop Finished")

6 Demonstration of else with loop
for i in range(1,6):
    print(i)
    else:
        print("Loop Executed Successfully")

Additional Practice Programs
Fibonacci Series
n=int(input("Enter Number of Terms : "))
a=0
b=1
print(a,b,end=" ")
for i in range(2,n):
    c=a+b
    print(c,end=" ")
    a=b
    b=c

Prime Number
num=int(input("Enter Number : "))
count=0
for i in range(1,num+1):
    if num%i==0:
        count+=1
        if count==2:
            print("Prime")
            else:
                print("Not Prime")

Armstrong Number
num=int(input("Enter Number : "))
temp=num
sum=0
while temp>0:
    digit=temp%10
    sum=sum+digit**3
    temp=temp//10
    if sum==num:
        print("Armstrong")
        else:
            print("Not Armstrong")

Number Palindrome
num=int(input("Enter Number : "))
temp=num
rev=0
while temp>0:
    digit=temp%10
    rev=rev*10+digit
    temp=temp//10
    if rev==num:
        print("Palindrome")
        else:
            print("Not Palindrome")

        
Multiplication Table
n=int(input("Enter Number : "))
for i in range(1,11):
    print(n,"x",i,"=",n*i)

