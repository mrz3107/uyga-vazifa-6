a = 5
b = 8

if a > b:
    print("Kattasi:", a)
else:
    print("Kattasi:", b)


javob = 1
for i in range(1, 11):
    javob *= i
print("1 dan 10 gacha sonlar ko'paytmasi:", javob)


for i in range(1, 51):
    if i % 2 == 0:
        print(i, end=' ')


for i in range(10):
    print("Salom")


ball = 5
if ball == 5:
    print("A'lo")
else:
    print("Yaxshiroq harakat qil")


a = [1, 2, 3, 4, 5]
max_son = max(a)
print("Eng katta son:", max_son)


a = [1, 2, 3, 4, 5]
min_son = min(a)
print("Eng kichik son:", min_son)


a = (1, 2, 3, 4, 5)
toq_sonlar = [i for i in a if i % 2 != 0]
print("Toq sonlar:", toq_sonlar)


s = {1, 2, 3, 4, 5, 6}
javobi = 1
for i in s:
    javobi *= i
print("Set sonlar ko'paytmasi:", javobi)


soz = "Salom"
print(soz[::-1])


soz = "Dasturchi"
print(soz[4:7])  