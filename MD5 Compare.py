import hashlib


# Compare contents directly. MD5 is only printed for legacy checksum compatibility.
print("First File Absolute Path")
with open(input(""), "rb") as first:
    first_bytes = first.read()

print("Second file Absolute Path")
with open(input(""), "rb") as second:
    second_bytes = second.read()

same = first_bytes == second_bytes
print("Yes" if same else "No")
print(same)
print(hashlib.md5(first_bytes, usedforsecurity=False).hexdigest())
print(hashlib.md5(second_bytes, usedforsecurity=False).hexdigest())
