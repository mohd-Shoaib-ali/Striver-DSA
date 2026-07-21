#Strivers Star and pattern problems
#=================================
'''1.pattern one
  *  *  *  *
  *  *  *  *
  *  *  *  *
  *  *  *  *'''

for i in range(4):
    print(" * "*4,)

for i in range(4):
    for j in range(4):
        print("*",end=" ")
    print()

#2.pattern two
'''*
   **
   ***
   ****'''
for i in range(5):
    print("*"*i)


#3.pattern 3
'''
1
1 2
1 2 3
1 2 3 4
1 2 3 4 5 '''

for i in range(1,7):
    for j in range(1,i+1):
        print(j,end=" ")
    print()

#4.pattern 4
'''
1
2 2
3 3 3
4 4 4 4
5 5 5 5 5'''

for i in range(1,7):
    for j in range(1,i+1):
        print(i,end=" ")
    print()

#5.pattern 5
'''
*****
****
***
**
*'''
for i in range(5,0,-1):
    print("*"*i)
#======================
N=5
for i in range(N):
            # Inner loop for columns
            # Number of stars decreases with each row
    for j in range(N, i, -1):
        print("*", end=" ")
            # Move to next line
    print()

#6.pattern 6
'''
1 2 3 4 5
1 2 3 4
1 2 3
1 2
1'''
n=5
for i in range(n+1,0,-1):
    for j in range(1,i):
        print(j,end=" ")
    print()

#7.pattern-7
'''
        *
      * * *
    * * * * *
  * * * * * * *
* * * * * * * * *  '''

n = 5
for i in range(n):
    for j in range(n - i - 1):
        print(" ", end=" ")
    for j in range(2 * i + 1):
        print("*", end=" ")
    print()

#8.pattern-8
'''
*********
 *******
  *****
   ***
    *     '''

n = 5
for i in range(n):
    print(" "*i+"*"*(2*(n-i)-1))


#=====================
n = 5
for i in range(n):
    for j in range(i):
        print(" ",end="")
    for j in range(2*(n-i)-1):
        print("*",end="")
    print()


#9.pattern-9
'''
    *
   ***
  *****
 *******
*********
*********
 *******
  *****
   ***
    *
'''
n = 5
for i in range(n):
    print(" "*(n-1-i)+"*"*(2*i+1))
for i in range(n):
    print(" "*i+"*"*(2*(n-i)-1))


#10.pattern-10
'''

*
**
***
****
*****
****
***
**
*
'''
n = 5
for i in range(1,n+1):
    print("*"*i)
for i in range(n-1,0,-1):
    print("*"*i)

#11.pattern-11
'''
1
01
101
0101
10101
      '''
n = 5

for i in range(1, n + 1):
    if i % 2 == 1:
        num = 1
    else:
        num = 0

    for j in range(i):
        print(num, end="")
        num = 1 - num      # Toggle between 1 and 0
    print()