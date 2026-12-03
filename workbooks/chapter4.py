title = " Hello ".strip()
valid = 1 <= len(title) <= 160
if valid:
    print("Ready")
else:
    print("Check title")

views = 25
if views == 0:
    label = "New"
elif views < 100:
    label = "Growing"
else:
    label = "Popular"
print(label)

signed_in = True
user_id = "user-a"
author_id = "user-b"
can_edit = signed_in and user_id == author_id
print(can_edit)
print(not signed_in)

