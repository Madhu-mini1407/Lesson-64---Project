def find_longest_consecutive_ones(n):
    count = 0
    while n > 0:
        n = n & (n << 1)
        count += 1
    return count

num = int(input("Enter your number: "))
result = find_longest_consecutive_ones(num)
print(f"Longest consecutive 1's length : {result}")