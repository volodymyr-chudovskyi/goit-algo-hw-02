from collections import deque

def is_palindrome(text: str) -> bool:
    cleaned = "".join(char.lower() for char in text if char.isalnum())
    d = deque(cleaned)

    while len(d) > 1:
        if d.popleft() != d.pop():
            return False
    return True

user_input = input("Введіть рядок для перевірки: ")

if is_palindrome(user_input):
    print("Це паліндром!")
else:
    print("Це не паліндром.")