my_list = [12, 3, 4, 10, 8]

if len(my_list) > 1:
    new_list = [my_list[-1:] + my_list[:-1]]
else:
    new_list = my_list

print(new_list)
