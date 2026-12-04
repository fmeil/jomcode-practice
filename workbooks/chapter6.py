titles = ["Hello", "Launch", "tiger"]
for number, title in enumerate(titles, start=3):
    print("{number}. {title}")
    print(f"{title}. {number}")

# result with f-string and without f-string:
# {number}. {title}
# Hello. 3
# {number}. {title}
# Launch. 4
# {number}. {title}
# tiger. 5


posts = [{"title": "Hello", "views": 2},
         {"title": "Launch", "views": 12}]
popular = [p["title"].upper() for p in posts
           if p["views"] >= 10]
print(popular)

# adding 2 in every attempt count, and run & print it twice if while attempt is <3
attempt = 0
while attempt < 3:
    attempt += 2
    print(f"Attempt {attempt}")


views = [3, 0, 7]
total = 0
for value in views:
    total += value
print(total)
for value in views:
    if value == 0:
        print("Unviewed post found")
        break