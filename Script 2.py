from functools import reduce
nums = [10, 45, 78, 23, 90, 12]
largest = reduce(lambda x, y: x if x > y else y, nums)
print(largest)