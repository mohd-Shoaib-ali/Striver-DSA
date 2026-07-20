#1.Count all Digits of a Number

num=int(input("Input: "))

count=0

while num>0:

    dig=num%10

    count+=1

    num//=10

print(count)    

#2.Reverse a number

num=int(input("Input: "))

rev=0

while num>0:

   dig=num%10

   rev=rev*10+dig

   num//=10  

print(rev)

#3.Given number is palindrome or not

num=int(input("Input: "))

temp=num

rev=0

while num>0:

   dig=num%10

   rev=rev*10+dig

   num//=10



print("Pallindrome" if rev==temp else "Not Pallindrome")


#4.GCD of Two Numbers

import math

a=int(input("a: "))

b=int(input("b: "))

print(math.gcd(a,b))

#====================

a=int(input("a: "))

b=int(input("b: "))

for i in range(min(a,b),0,-1):

   if a%i==0  and b%i==0:

       print(i)


#5.Armstrong or not

a=int(input("a: "))

temp=a

length=int(len(str(a)))

ans=0

while a>0:

   dig=a%10

   ans+=dig**length

   a//=10

print("Armstrong" if ans==temp else "Not Armstrong")


#6.Print all Divisors

a=int(input("a: "))

for i in range(1,a+1):

   if a%i==0:

       print(i,end=" ")

#7.Check for Prime Number

num = int(input("Enter a number: "))



if num <= 1:

   print("Not Prime")

else:

   is_prime = True



   for i in range(2, int(num**0.5) + 1):

       if num % i == 0:

           is_prime = False

           break



   if is_prime:

       print("Prime Number")

   else:

       print("Not Prime")

