
def merge_sort(arr):
    if len(arr) > 1:
        mid = len(arr)//2
        print(arr[:mid])
        print(arr[mid:])


# main program
arr = [5, 1, 8, 3, 6, 9, 2, 4]
merge_sort(arr)
