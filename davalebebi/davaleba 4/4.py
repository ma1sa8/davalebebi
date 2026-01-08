def merge_sorted_lists(a, b, reverse=False):
    i, j = 0, 0
    merged = []

    while i < len(a) and j < len(b):
        if a[i] <= b[j]:
            merged.append(a[i])
            i += 1
        else:
            merged.append(b[j])
            j += 1

    while i < len(a):
        merged.append(a[i])
        i += 1

    while j < len(b):
        merged.append(b[j])
        j += 1

    if reverse:
        left, right = 0, len(merged) - 1
        while left < right:
            merged[left], merged[right] = merged[right], merged[left]
            left += 1
            right -= 1

    return merged


print(merge_sorted_lists([1, 3, 10], [0, 4, 7, 9]))                 
print(merge_sorted_lists([1, 3, 10], [0, 4, 7, 9], True))          
print(merge_sorted_lists([2, 2, 5], [1, 2, 6, 8], reverse=True))  
