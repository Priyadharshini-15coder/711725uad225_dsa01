def max_sum_subarray(nums, k):
    # 1. Sum the first k items.
    # 2. Slide: add the new item, drop the old one, keep the best.
    window = sum(nums[:k])                  # first window
    best = window
    for i in range(k, len(nums)):
        window += nums[i] - nums[i - k]     # add the new, drop the old
        best = max(best, window)
    return best


print(max_sum_subarray([2, 1, 5, 1, 3, 2], 3))
print(max_sum_subarray([2, 3, 4, 1, 5], 2))
