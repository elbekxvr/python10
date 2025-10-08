for i in range(1, 21):
    if i == 15:
        break
    print(i)

for i in range(5):
    son = int(input(str(i + 1) + "-sonni kiriting: "))
    if son < 0:
        continue
    print("Musbat son:", son)

matn = input("Matn kiriting: ")
unlilar = "abdujalil"

for harf in matn:
    if harf in unlilar:
        continue
    print(harf)

son = int(input("Son kiriting: "))

for i in range(1, son + 1):
    if i % 7 == 0:
        print("7 ga bo‘linadigan birinchi son:", i)
        break

royxat = [3, 5, 7, -2, 8, 10]

for son in royxat:
    if son < 0:
        print("Manfiy son topildi:", son)
        break
    print("Son:", son)






