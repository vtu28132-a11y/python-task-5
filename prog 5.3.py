def merge_sort(arr):
    if len(arr)>1:
        #Find the middle point
        mid=len(arr)//2
        #Divide into two halves
        left_half=arr[:mid]
        right_half=arr[mid:]
        #Recursive call for each half
        merge_sort(left_half)
        merge_sort(right_half)
        #Merginf process
        i=j=k=0
        #Compare and merge
        while i<len(left_half) and j<len(right_half):
            if left_half[i]<right_half[j]:
                arr[k]=left_half[i]
                i+=1
            else:
                arr[k]=right_half[j]
                j+=1
            k+=1
        #Copy remaining elements
        while i<len(left_half):
            arr[k]=left_half[i]
            i+=1
            k+=1
        while j<len(right_half):
            arr[k]=right_half[j]
            j+=1
            k+=1
#Main program
n=int(input("Enter number of elements:"))
arr=list(map(int,input("Enter elements:").split()))
print("Original List:",arr)
merge_sort(arr)
print("Sorted List:",arr)
