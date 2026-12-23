numbers = [10,20,30,40]

print(numbers[0])
print(numbers[2])
print(numbers[-1])

for number in numbers:
    print(number)

for index in range (len(numbers)):
    print(numbers[index])
    
for index,value in enumerate(numbers):
    print(f"index is {index} and value is {value}")

def calculatesum(list : []) -> int :
    return sum(list)

def printnumber(list :[]) :
    print("------------------------------------------")
    for index,value in enumerate(numbers):
        print(f"index is {index} and value is {value}")


print(calculatesum(numbers))

# insert and append in list 
# Insertion at the Beginning O(n) -> The existing elements must shift one position to the right
numbers.insert(1,15)
numbers.append(40)

for index,value in enumerate(numbers):
    print(f"index is {index} and value is {value}")

# delete in python

numbers.pop()
printnumber(numbers)

numbers.pop(1)
printnumber(numbers)

# PROBLEM 1 : Array Reversal

numbers = [10, 20, 30, 40, 50]

reversed_numbers = numbers[::-1]

print(reversed_numbers)

# APPROCH 2 : two pointer
#The two-pointer approach modifies the original list without creating another list.

def reversenumber(list:[]) -> [] :
    left =0 
    right = len(list)-1 
    while (left < right):
        list[left],list[right] = (list[right], list[left])
        left +=1 
        right -=1
    
    return list

reverse = reversenumber(numbers)
print(reverse)

# PROBLEM 2 : Finding the Second-Largest- distinct Element

numbers = [10, 45, 20, 67, 34]
sortedset = sorted(set(numbers))
secondlargest = sortedset[-2]
print(secondlargest)

# APPROACH 2 : single traversal, keep two numbers largest and second largest 

# PROBLEM 3: Removing Duplicates

# APPROACH 1 : use the set 

# PROBLEM 4 : Rotate an Array- Rotate an array to the right by k positions.

# PROBLEM 5 ; Move Zeroes - Move all zeroes to the end while maintaining the relative order of nonzero elements.

numbers = [0, 1, 0, 3, 12]

def movezero(list:[]) :
    
    for index in range(len(list)-1):
        print("index is ",index , list)
        if list[index] == 0 :
            list[index+1], list[index] = (list[index],list[index+1])
    
    print(list)

def movezero2(list:[]) :
    left= 0
    for index in range(len(list)-1):
        print("index is ",index , list)
        if list[index] != 0 :
            list[left], list[index] = (list[index],list[left])
            left +=1
    
    print(list)


movezero(numbers)
movezero2(numbers)

