
#Product of array excepy sef 
def product_array_except_self(nums):

    n = len(nums)
    res = [1] * n

    prefix = 1
    for i in range(n):
        res[i] = prefix
        prefix *= nums[i]

    suffix = 1
    for i in range(n - 1, -1, -1):
        res[i] *= suffix
        suffix *= nums[i]

    return res


def check(arr):
    max_sum=arr[0]
    curr_sum=arr[0]
    for i in range(1,len(arr)):
        curr_sum=max(arr[i],curr_sum+arr[i])
        max_sum=max(max_sum,curr_sum)
    return max_sum

print(check([-2,1,-3,4,-1,2,1,-5,4]))



def maxProduct(nums):
    curr_max = nums[0]
    curr_min = nums[0]
    result = nums[0]

    for num in nums[1:]:

        temp = curr_max

        curr_max = max(num, num * curr_max, num * curr_min)
        curr_min = min(num, num * temp, num * curr_min)

        result = max(result, curr_max)

    return result 