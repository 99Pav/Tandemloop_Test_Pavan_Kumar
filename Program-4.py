numbers = [1, 2, 8, 9, 12, 46, 76, 82, 15, 20, 30]

result = {i: 0 for i in range(1, 10)}

for num in numbers:
    for div in range(1, 10):
        if num % div == 0:
            result[div] += 1

print(result)
