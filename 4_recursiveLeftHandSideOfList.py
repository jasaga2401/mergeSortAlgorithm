
# 2 How the algorithm navigates down the left hand side of the list
def merge_sort(arr):
    print(arr)
    if len(arr) > 1:
        mid = len(arr)//2
        left = arr[:mid]        
        print(left)        
        
        merge_sort(left)
        

# main program
arr = [5, 1, 8, 3, 6, 9, 2, 4]
merge_sort(arr)
