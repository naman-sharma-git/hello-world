import re

s1 = "We are learning python here"

pat = r"[A-Z][a-z]"

answer = re.match(pat , s1)
print(answer)

s1 = "We are learning python here"

pat = r"\b[a-z]{3}\b"

answer = re.findall(pat , s1)
print(answer)


phone = "jhon-0123456789 , miya-9738291837 , sweety-9132456732"
pat = r"[0-9]{10}" 
obje = re.search(pat, phone)
print(obje)

phone = "jhon-0123456789 , miya-9738291837 , sweety-9132456732 , angela-983672"
pat = r"[0-9]{10}" 
obje = re.findall(pat, phone)
print(obje)

phone = "jhon-0123456789 , miya-9738291837 , sweety-9132456732 , angela-983672 , python.4.14.6"

pat = r"[0-9]+" 
obje = re.findall(pat, phone)
print(obje)


phone = "jhon-0123456789 , miya-9738291837 , sweety-9132456732 , angela-983672 , python.4.14.6"

pat = r"[0-9]{7,10}" 
obje = re.findall(pat, phone)
print(obje)


phone = "jhon-0123456789 , miya-9738291837 , sweety-9132456732 , angela-983672 , python.4.14.6"

pat = r"[0-9]{7,}" 
obje = re.findall(pat, phone)
print(obje)


phone = "jhon-0123456789 , miya-9738291837 , sweety-9132456732 , angela-983672 , python.4.14.6"

pat = r"[0-9]{7,10}" 
obje = re.findall(pat, phone)
print(obje)

phone = "jhon-0123456789 , miya-9738291837 , sweety-9132456732 , angela-983672 , python.4.14.6 , dan-123454321675456"

pat = r"[0-9]{7,15}" 
obje = re.findall(pat, phone)
print(obje)


phone = "jhon-0123456789 , miya-9738291837 , sweety-9132456732 , angela-983672 , python.4.14.6 , dan-123454321675456 , sam-124567890987654321"

pat = r"[0-9]{7,15}" 
obje = re.findall(pat, phone)
print(obje)


phone = "jhon-0123456789 , miya-9738291837 , sweety-9132456732 , angela-983672 , python.4.14.6 , dan-123454321675456 , sam-124567890987654321"

pat = r"[0-9]{7,15}\b" 
obje = re.findall(pat, phone)
print(obje)



phone = "jhon-0123456789 , miya-9738291837 , sweety-9132456732 , angela-983672 , python.4.14.6 , dan-123454321675456 , sam-124567890987654321"

pat = r"\b[0-9]{7,15}\b" 
obje = re.findall(pat, phone)
print(obje)

for match in obje:
    print(match)
    