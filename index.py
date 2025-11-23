def quicksort_trace(arr):
    steps = []
    def qs(a, low, high):
        if low < high:
            p = partition(a, low, high)
            steps.append((a.copy(), p))
            qs(a, low, p - 1)
            qs(a, p + 1, high)

    def partition(a, low, high):
        pivot = a[high]
        i = low - 1
        for j in range(low, high):
            if a[j] <= pivot:
                i += 1
                a[i], a[j] = a[j], a[i]
        a[i+1], a[high] = a[high], a[i+1]
        return i + 1

    array_copy = arr.copy()
    qs(array_copy, 0, len(arr) - 1)
    return steps

def bottom_up_heap(arr):
    steps = []
    
    def heapify(a, n, i):
        largest = i
        l = 2*i + 1
        r = 2*i + 2

        if l < n and a[l] > a[largest]:
            largest = l
        if r < n and a[r] > a[largest]:
            largest = r
        if largest != i:
            a[i], a[largest] = a[largest], a[i]
            steps.append(a.copy())
            heapify(a, n, largest)

    array_copy = arr.copy()
    n = len(arr)
    for i in range(n//2 - 1, -1, -1):
        heapify(array_copy, n, i)

    return steps


def compare_merge_quick():
    return {
        "Merge Sort": {"Time": "O(n log n)", "Space": "O(n)"},
        "Quick Sort": {"Time": "Avg O(n log n), Worst O(n^2)", "Space": "O(log n)"}
    }


def merge_insertion_sort(arr, threshold=10):
    if len(arr) <= threshold:
        return insertion_sort(arr)

    mid = len(arr)//2
    left = merge_insertion_sort(arr[:mid])
    right = merge_insertion_sort(arr[mid:])
    return merge(left, right)

def insertion_sort(a):
    for i in range(1, len(a)):
        key = a[i]
        j = i - 1
        while j >= 0 and a[j] > key:
            a[j+1] = a[j]
            j -= 1
        a[j+1] = key
    return a

def merge(L, R):
    i = j = 0
    merged = []
    while i < len(L) and j < len(R):
        merged.append(L[i] if L[i] < R[j] else R[j])
        if L[i] < R[j]: i += 1
        else: j += 1
    merged.extend(L[i:])
    merged.extend(R[j:])
    return merged

class Node:
    def __init__(self, val):
        self.val = val
        self.next = None

def split_list(head):
    slow = fast = head
    prev = None
    while fast and fast.next:
        prev = slow
        slow = slow.next
        fast = fast.next.next
    prev.next = None
    return head, slow

def merge_lists(l1, l2):
    dummy = Node(0)
    tail = dummy
    while l1 and l2:
        if l1.val < l2.val:
            tail.next = l1
            l1 = l1.next
        else:
            tail.next = l2
            l2 = l2.next
        tail = tail.next
    tail.next = l1 or l2
    return dummy.next

def linkedlist_merge_sort(head):
    if not head or not head.next:
        return head
    left, right = split_list(head)
    left = linkedlist_merge_sort(left)
    right = linkedlist_merge_sort(right)
    return merge_lists(left, right)


def insertion_sort_comparisons(arr):
    comparisons = 0
    a = arr.copy()
    for i in range(1, len(a)):
        key = a[i]
        j = i - 1
        while j >= 0:
            comparisons += 1
            if a[j] > key:
                a[j+1] = a[j]
                j -= 1
            else:
                break
        a[j+1] = key
    return a, comparisons


def counting_sort(arr):
    m = max(arr)
    count = [0] * (m + 1)
    for num in arr:
        count[num] += 1

    sorted_arr = []
    for value, freq in enumerate(count):
        sorted_arr.extend([value] * freq)
    return sorted_arr


def bottom_up_merge_sort(arr):
    width = 1
    n = len(arr)
    result = arr.copy()
    
    while width < n:
        for i in range(0, n, width * 2):
            left = result[i:i+width]
            right = result[i+width:i+width*2]
            result[i:i+width*2] = merge(left, right)
        width *= 2
    return result


def hash_positions(keys):
    return {k: k % 10 for k in keys}

def binary_search_steps(arr, target):
    steps = []
    low, high = 0, len(arr)-1

    while low <= high:
        mid = (low + high) // 2
        steps.append((low, mid, high, arr[mid]))

        if arr[mid] == target:
            return steps, mid
        elif arr[mid] < target:
            low = mid + 1
        else:
            high = mid - 1

    return steps, -1

def quickselect(arr, k):
    steps = []

    def select(a, k):
        pivot = a[len(a)//2]
        lows = [x for x in a if x < pivot]
        highs = [x for x in a if x > pivot]
        pivots = [x for x in a if x == pivot]

        steps.append((a.copy(), pivot))

        if k < len(lows):
            return select(lows, k)
        elif k < len(lows) + len(pivots):
            return pivot
        else:
            return select(highs, k - len(lows) - len(pivots))

    return select(arr, k), steps

def sequential_search(arr, target):
    comparisons = 0
    for i, v in enumerate(arr):
        comparisons += 1
        if v == target:
            return i, comparisons
    return -1, comparisons

def selection_sort_steps(arr):
    steps = []
    swaps = 0
    a = arr.copy()

    for i in range(len(a)):
        min_idx = i
        for j in range(i+1, len(a)):
            if a[j] < a[min_idx]:
                min_idx = j

        if min_idx != i:
            a[i], a[min_idx] = a[min_idx], a[i]
            swaps += 1
        steps.append(a.copy())

    return steps, swaps

def binary_search_complexity():
    return {
        "Average Case": "O(log n)",
        "Worst Case": "O(log n)",
        "Worst Case Scenario": "When the element is not present or always at far ends",
        "Average Case Scenario": "Random distribution of data and target"
    }

def optimized_seq_search(arr, target):
    comparisons = 0
    for i, v in enumerate(arr):
        comparisons += 1
        if v == target:
            return i, comparisons
    return -1, comparisons


if __name__ == "__main__":
    arr = [5, 3, 8, 1, 2]

    print("QuickSort Trace:")
    print(quicksort_trace(arr))

    print("\nBottom Up Heap:")
    print(bottom_up_heap(arr))

    print("\nMerge-Insertion Sort:")
    print(merge_insertion_sort(arr))

    print("\nCounting Sort:")
    print(counting_sort(arr))

    print("\nBinary Search Steps:")
    print(binary_search_steps([1,2,3,4,5,6,7], 6))

    print("\nQuickselect k=2:")
    print(quickselect(arr, 2))
