
# 3 How the algorithm divides the list into individual items using recursion
#   for both sides of the list
def merge_sort(arr):
    print(arr)
    if len(arr) > 1:
        mid = len(arr)//2
        left = arr[:mid]
        right = arr[mid:]
        print(left)
        print(arr[mid:])
        
        merge_sort(left)
        merge_sort(right)

# main program
arr = [5, 1, 8, 3, 6, 9, 2, 4]
merge_sort(arr)
