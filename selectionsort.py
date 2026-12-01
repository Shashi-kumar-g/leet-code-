##from bubblesort import bubble_sort


def selectionsort(arr):
    n = len(arr)
    for i in range(n):
        for j in range(0,n-1):
            if arr[j]>arr[j+1]:
                arr[j],arr[j+1]=arr[j+1],arr[j]


arr=[5,6,3,2,1,4]
bubble_sort(arr)
print(arr)

