def bubble_sort(arr):
    a = arr[:]
    n = len(a)
    for i in range(n - 1):
        for j in range(n - 1 - i):
            if a[j] > a[j + 1]:
                a[j], a[j + 1] = a[j + 1], a[j]
        print(f"{i+1}회전: {a}")
    return a

def selection_sort(arr):
    a = arr[:]
    for i in range(len(a) - 1):
        min_idx = i
        for j in range(i + 1, len(a)):
            if a[j] < a[min_idx]:
                min_idx = j
        a[i], a[min_idx] = a[min_idx], a[i]
        print(f"{i+1}회전: {a}")
    return a

data = [8, 5, 6, 2, 4]
print("[버블 정렬]");  bubble_sort(data)
print("[선택 정렬]");  selection_sort(data)
