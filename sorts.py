def bubble_sort(l):
    n = len(l)
    for i in range(n):
        for j in range(0, n - i - 1):
            if l[j] > l[j + 1]:
                l[j], l[j + 1] = l[j + 1], l[j]
    return l


def selection_sort(l):
    k = 0
    for i in range(len(l)):
        lowest_value_index = i
        for j in range(i + 1, len(l)):
            if l[j] < l[lowest_value_index]:
                lowest_value_index = j
        l[i], l[lowest_value_index] = l[lowest_value_index], l[i]
    return l


def insertion_sort(l):
    for i in range(1, len(l)):
        item_to_insert = l[i]
        j = i - 1
        while j >= 0 and l[j] > item_to_insert:
            l[j + 1] = l[j]
            j -= 1
        l[j + 1] = item_to_insert
    return l
