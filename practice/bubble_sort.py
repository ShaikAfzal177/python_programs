def bubble_sort(arr):
    n=len(arr)-1
    for i in range(n,0,-1):
        for j in range(i):
            if arr[j]>arr[j+1]:
                temp=arr[j]
                arr[j]=arr[j+1]
                arr[j+1]=temp
    return arr

arr=[64,25,12,22,11]
result=bubble_sort(arr)
print(result)