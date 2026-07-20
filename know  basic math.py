#1.Count all Digits of a Number

num=int(input("Input: "))

count=0

while num>0:

    dig=num%10

    count+=1

    num//=10

print(count)    







