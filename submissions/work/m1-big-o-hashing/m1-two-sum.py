def two_sum(nums, target):
    # Return [i, j] witwo_sum([2, 7, 11, 15], 9)  ->  [0, 1]     because 2 + 7 = 9
    seen = {}
    for i, num in enumerate(nums):
        partner = target - num
        if partner in seen:
            return [seen[partner], i]

        seen[num] = i
    return []


print(two_sum([2, 7, 11, 15], 9))
print(two_sum([3, 2, 4], 6))
print(two_sum([3, 3], 6))
