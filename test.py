nums = [1,2,3]
for num in nums:
    nums.append(num)
    if len(nums)==6:
        break
print(nums)