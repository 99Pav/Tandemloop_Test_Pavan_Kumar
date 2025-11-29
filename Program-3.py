a = int(input("Enter a: "))

limit = a if a % 2 != 0 else a - 1

result = []
for i in range(1, limit + 1, 2):
    result.append(i)

print(", ".join(map(str, result)))
