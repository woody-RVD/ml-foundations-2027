n = 1260
count = 0

count_types = [500, 100, 50, 10]

for coin in count_types:
    count += n // coin
    n %= coin

print(count)