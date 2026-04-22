def insertion_sort(a):
    """
    Purpose: Sorts using the insertion method.
    Complexity: Best O(n), Avg/Worst O(n^2). Extra Space: O(1). 
    Stable: Yes. In-place: Yes.
    """
    arr = []
    for item in a:
        arr.append(item)
        
    for i in range(1, len(arr)):
        key = arr[i]
        j = i - 1
        while j >= 0 and arr[j] > key:
            arr[j + 1] = arr[j]
            j = j - 1
        arr[j + 1] = key
    return arr

def merge_sort(a):
    """
    Purpose: Sorts using divide and conquer (merge).
    Complexity: Best/Avg/Worst O(n log n). Extra Space: O(n). 
    Stable: Yes. In-place: No.
    """
    if len(a) <= 1:
        return a
    
    mid = len(a) // 2
    left_half = []
    for i in range(0, mid):
        left_half.append(a[i])
    
    right_half = []
    for i in range(mid, len(a)):
        right_half.append(a[i])
        
    left_sorted = merge_sort(left_half)
    right_sorted = merge_sort(right_half)
    
    return merge(left_sorted, right_sorted)

def merge(left, right):
    result = []
    i = 0
    j = 0
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            result.append(left[i])
            i = i + 1
        else:
            result.append(right[j])
            j = j + 1
            
    while i < len(left):
        result.append(left[i])
        i = i + 1
    while j < len(right):
        result.append(right[j])
        j = j + 1
    return result

def quick_sort(a):
    """
    Purpose: Sorts using last-element pivot partitioning.
    Complexity: Best/Avg O(n log n), Worst O(n^2). Extra Space: O(log n). 
    Stable: No. In-place: Yes (on copy).
    """
    arr = []
    for item in a:
        arr.append(item)
    
    quick_sort_recursive(arr, 0, len(arr) - 1)
    return arr

def quick_sort_recursive(arr, low, high):
    if low < high:
        pivot_index = partition(arr, low, high)
        quick_sort_recursive(arr, low, pivot_index - 1)
        quick_sort_recursive(arr, pivot_index + 1, high)

def partition(arr, low, high):
    pivot = arr[high]
    i = low - 1
    for j in range(low, high):
        if arr[j] <= pivot:
            i = i + 1
            temp = arr[i]
            arr[i] = arr[j]
            arr[j] = temp
            
    temp = arr[i + 1]
    arr[i + 1] = arr[high]
    arr[high] = temp
    return i + 1

def heap_sort(a):
    """
    Purpose: Sorts using a binary max-heap.
    Complexity: Best/Avg/Worst O(n log n). Extra Space: O(1). 
    Stable: No. In-place: Yes.
    """
    arr = []
    for item in a:
        arr.append(item)
    n = len(arr)
    
    for i in range(n // 2 - 1, -1, -1):
        heapify(arr, n, i)
        
    for i in range(n - 1, 0, -1):
        temp = arr[0]
        arr[0] = arr[i]
        arr[i] = temp
        heapify(arr, i, 0)
    return arr

def heapify(arr, n, i):
    largest = i
    left = 2 * i + 1
    right = 2 * i + 2
    
    if left < n and arr[left] > arr[largest]:
        largest = left
    if right < n and arr[right] > arr[largest]:
        largest = right
        
    if largest != i:
        temp = arr[i]
        arr[i] = arr[largest]
        arr[largest] = temp
        heapify(arr, n, largest)