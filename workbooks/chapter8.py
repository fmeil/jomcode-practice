from pathlib import Path
path = Path("posts") / "draft.json"
print(path.name)
print(path.suffix)


class Post:
    def __init__(self, title: str):
        self.title = title.strip()

    def preview(self) -> str:
        return self.title[:5]

post = Post(" Hello world ")
print(post.preview())

# class test:
#     def __init__(self, a, b, c):
#         self.a = a
#         self.b = b
#         self.c = c
#     def increment (self):
#         self.value += 1 self.a + self.b + self.c

#     def decrement(self):
#         self.value -= 1 self.a + self.b + self.c


def image_label(path: str | None) -> str:
    return "No image" if path is None else path

print(image_label(None))
print(image_label("a/photo.png"))


import json
def main():
    print(json.dumps({"ok": True}))

if __name__ == "__main__":
    main()