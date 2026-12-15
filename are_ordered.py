def are_ordered(lst): 
    return lst == sorted(lst) or lst == sorted(lst, reverse=True)

print(are_ordered([1, 5, 6, 8]))