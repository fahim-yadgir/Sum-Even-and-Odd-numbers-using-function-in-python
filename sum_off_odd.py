def sum_odd(lst):
    total = 0
    for i in lst:
        if i %2 != 0:
            total += i
    return total
print(sum_odd([3,5,2,1]))