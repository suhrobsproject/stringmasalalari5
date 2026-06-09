s1 = input()
s2 = input()

if s2 in s1:
    idx = s1.rfind(s2)
    s1 = s1[:idx] + s1[idx + len(s2):]

print(s1)
