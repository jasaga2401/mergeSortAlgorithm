# create a merge sort using Recursion
def merge_sort(arr):
    if len(arr) > 1:
        mid = len(arr)//2
        left = arr[:mid]
        right = arr[mid:]
        print('Dividing stage - left value is: ', left)        
        merge_sort(left)
        print('Dividing stage - right value is: ', right)
        merge_sort(right)
        
        i = j = k = 0
        print('beginning: ', arr)
        print('left is: ', left)
        print('right is: ', right)
        
        while i < len(left) and j < len(right):
            print('i, j, k values - i: ', i, ' j: ', j, ' k: ', k)
            if left[i] < right[j]:
                arr[k]=left[i]
                i += 1
                print('first loop(left):', arr)
            else:
                arr[k]=right[j]
                j += 1
                print('first loop(right):', arr)
            k += 1           
            
        print('value for i: ', i, ' value for len(left) is: ', len(left))    
        while i < len(left):
            arr[k]=left[i]
            i += 1
            k += 1
            print('Output second loop: ', arr)

        print('value for j: ', j, ' value for len(left) is: ', len(right))     
        while j < len(right):
            arr[k]=right[j]
            j += 1
            k += 1
            print('Output third loop: ', arr)

    print('Just before arr is returned, arr is: ', arr)        
    return arr

# merge_sort algorithm
arr = [5, 1, 8, 3, 6, 9, 2, 4]
print(arr)

merge_sort(arr)
print(arr)
