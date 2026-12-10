my_list = ["хліб", "молоко", "яйця", "сир", "яблука"]
friend_list = ["молоко", "банани", "яйця", "сік", "печиво"]

new = my_list + friend_list

print(new)

new_items = list(set(my_list) | set(friend_list))

print(new_items)

common = list(set(my_list).intersection((friend_list)))

print(common)

only_my_items = list(set(my_list) - set(friend_list))

print(only_my_items)

