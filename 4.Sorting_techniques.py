1.#Selection Sort
#===============

arr=[22,12,32,10,15,31,6]
n=len(arr)
for i in range(n-1):
    min_index=i
    for j in range(i+1,n):
        if arr[j]<arr[min_index]:
            min_index=j
 
        arr[i],arr[min_index]=arr[min_index],arr[i]
print(arr)
2.#Bubble Sort
#================

arr = [5, 3, 8, 4, 2]

n = len(arr)

for i in range(n - 1):

    for j in range(n - i - 1):

        if arr[j] > arr[j + 1]:
            arr[j], arr[j + 1] = arr[j + 1], arr[j]

print(arr)

3.#Insertion Sorting
#==================

arr = [5, 3, 8, 4, 2]

for i in range(1, len(arr)):

    key = arr[i]
    j = i - 1

    while j >= 0 and arr[j] > key:
        arr[j + 1] = arr[j]
        j -= 1

    arr[j + 1] = key

print(arr)
