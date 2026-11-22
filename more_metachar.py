import re

s1 = "python is a prgraming language"

# ^ it search only in starting 

pat = r"^[a-z]{6}"
obj = re.search(pat , s1)
print(obj)

# $ dollar sign is use to at the end of the string
pat = r"[a-z]{8}$"
obj = re.search(pat , s1)
print(obj)