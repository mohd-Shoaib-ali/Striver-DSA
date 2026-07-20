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





