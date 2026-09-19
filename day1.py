class Solution:
  def twoSum(self, nums, target):
      num_indices = {}
      for i, num in enumerate(nums):
          complement = target - num
          if complement in num_indices:
              return [num_indices[complement], i]
          num_indices[num] = i

# Testing the algorithm with the examples
solution = Solution()  
# Output the results
print("Output:", solution.twoSum([3, 2, 4], 6)) 
print("Output:", solution.twoSum([-1, -2, -3, -4, -5], -8)) 
print("Output:", solution.twoSum([10, 15, 21, 25, 30], 45))



#2_contains_duplicate
def contains_duplicate(nums: list[int]) -> bool:
    seen = set()
    for x in nums:
        if x in seen:
            return True
        seen.add(x)
    return False

# Example
print(contains_duplicate([1,2,3,1]))  # True
print(contains_duplicate([1,2,3,4]))  # False

#Best time to buy and sell stock


#3_buy sell stock

def check(prices:list)->int:
    min=float('inf')
    profit=0
    for price in prices:
        if price<min:
            min=price
        profit=max(profit,price-min)
    return profit
print(check([8, 6, 5, 2, 1,10]))