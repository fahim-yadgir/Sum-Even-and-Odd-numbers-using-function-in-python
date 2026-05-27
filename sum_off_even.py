def sum_even(lst):
    total = 0
    for i in lst:
        if i%2==0:
            total +=i

    return total

print(sum_even([2,6,3,1,4]))