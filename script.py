lst = [[1, 2], [3, 4], [5, 6]]
result = list(map(lambda x: list(map(lambda y: y + 5, x)), lst))
print(result)