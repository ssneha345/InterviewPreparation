## Topic: Prefix Sum, Subarrays & Kadane's Algorithm

# Understanding Subarrays - A subarray is a contiguous portion of an array.
# For an array containing n elements
# Number of nonempty contiguous subarrays:
# \frac{n(n+1)}{2}

#PROBLEM 1 : generate all subarray

numbers = [1,2,3,4,5]

for index in range(len(numbers)):
    for inner_index - index in range (len(numbers)):
        