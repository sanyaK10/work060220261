ryad = input("Введіть рядок: ")
r = input("Введіть слово яке вам треба порахувати: ")
com = 0
for i in range(len(ryad) - len(r) + 1):
    if ryad[i:i+len(r)] == r:
        com += 1
print(com)