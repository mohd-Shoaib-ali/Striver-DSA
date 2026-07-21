#BASIC HASHING

#1.Counting Frequencies of Array Elements

arr=[2,2,1,3,4,5,3,4,2]

freq={}

for i in arr:
    if i in freq:
        freq[i]+=1
    else:
        freq[i]=1
print(freq)   

#==============================
arr=[2,2,1,3,4,5,3,4,2]

freq={}

for i in arr:
    freq[i]=freq.get(i,0)+1
print(freq)    


#2.Highest Occurring Element in an Array

arr=[2,2,1,3,4,5,3,4,2]

freq={}

for i in arr:
    freq[i]=freq.get(i,0)+1
print(max(freq,key=freq.get))

