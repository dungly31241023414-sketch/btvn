# Câu 1
numbers = [1, 2, 3, 4, 5]
total = sum(numbers)
# Câu 2
numbers = [1, 2, 3, 4, 5]
result = 1
for x in numbers:
    result *= x
# Câu 3
numbers = [10, 25, 3, 99, 45]
largest = max(numbers)
# Câu 4
numbers = [10, 25, 3, 99, 45]
smallest = min(numbers)

# Câu 5
words = ['abc', 'xyz', 'aba', '1221']
count = 0
for w in words:
    if len(w) >= 2 and w[0] == w[-1]:
        count += 1
# Câu 6
tuples = [(2, 5), (1, 2), (4, 4), (2, 3), (2, 1)]
sorted_tuples = sorted(tuples, key=lambda x: x[-1])
# Câu 7
numbers = [1, 2, 2, 3, 4, 4, 5]
unique_numbers = list(set(numbers))
# Câu 8
numbers = []
is_empty = len(numbers) == 0
# Câu 9
numbers = [1, 2, 3, 4]
cloned_list = numbers.copy()
# Câu 10
words = ["apple", "dog", "banana", "hi"]
n = 3
long_words = [w for w in words if len(w) > n]
# Câu 11
list1 = [1, 2, 3, 4]
list2 = [4, 5, 6, 7]
common = False
for x in list1:
    if x in list2:
        common = True
        break
# Câu 12
colors = ['Red', 'Green', 'White', 'Black', 'Pink', 'Yellow']
result = [x for i, x in enumerate(colors) if i not in (0, 4, 5)]
# Câu 13
array_3d = [[['*' for _ in range(6)] for _ in range(4)] for _ in range(3)]
# Câu 14
numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9]
odd_numbers = [x for x in numbers if x % 2 != 0]
# Câu 15
import random
numbers = [1, 2, 3, 4, 5]
random.shuffle(numbers)
# Câu 16
squares = [x**2 for x in range(1, 31)]
result = squares[:5] + squares[-5:]
# Câu 17
def is_prime(n):
    if n < 2:
        return False
    for i in range(2, int(n**0.5) + 1):
        if n % i == 0:
            return False
    return True
numbers = [3, 5, 7, 13]
all_primes = all(is_prime(x) for x in numbers)
# Câu 18
from itertools import permutations
nums = [1, 2, 3]
all_perms = list(permutations(nums))
# Câu 19
list1 = [1, 2, 3, 4]
list2 = [3, 4, 5, 6]
diff1 = [x for x in list1 if x not in list2]
diff2 = [x for x in list2 if x not in list1]
# Câu 20
numbers = [10, 20, 30, 40]
indexes = list(enumerate(numbers))
# Câu 21
chars = ['h', 'e', 'l', 'l', 'o']
string = ''.join(chars)
# Câu 22
numbers = [10, 20, 30, 40, 50]
index_30 = numbers.index(30)
# Câu 23
shallow_list = [[1, 2], [3, 4], [5, 6]]
flat_list = [item for sublist in shallow_list for item in sublist]
# Câu 24
list1 = [1, 2, 3]
list2 = [4, 5, 6]
list1.extend(list2)
# Câu 25
import random
numbers = [10, 20, 30, 40, 50]
random_item = random.choice(numbers)
# Câu 26
list1 = [1, 2, 3, 4]
list2 = [3, 4, 1, 2]
circular_identical = any(list1 == list2[i:] + list2[:i] for i in range(len(list2)))
# Câu 27
numbers = [5, 1, 7, 3, 9]
second_smallest = sorted(set(numbers))[1]
# Câu 28
numbers = [5, 1, 7, 3, 9]
second_largest = sorted(set(numbers))[-2]
# Câu 29
numbers = [1, 2, 2, 3, 4, 4, 5]
unique_values = list(set(numbers))
# Câu 30
numbers = [1,2,2,3,3,3,4]
frequency = {}
for x in numbers:
    frequency[x] = frequency.get(x, 0)+1
# Câu 31
numbers = [10, 20, 30, 40, 50, 60]
low, high = 20, 50
count = sum(1 for x in numbers if low <= x <= high)
# Câu 32
main_list = [1, 2, 3, 4, 5]
sublist = [2, 3]
contains_sublist = any(main_list[i:i+len(sublist)] == sublist for i in range(len(main_list)-len(sublist)+1))
# Câu 33
nums = [1, 2, 3]
sublists = [[]]
for i in range(len(nums)):
    for j in range(i+1, len(nums)+1):
        sublists.append(nums[i:j])
# Câu 34
n = 30
sieve = [True] * (n+1)
sieve[0] = sieve[1] = False
for i in range(2, int(n**0.5)+1):
    if sieve[i]:
        for j in range(i*i, n+1, i):
            sieve[j] = False
primes = [i for i, val in enumerate(sieve) if val]
# Câu 35
lst = ['p', 'q']
n = 5
result = [x+str(i) for i in range(1, n+1) for x in lst]
# Câu 36
x = 123
id_number = id(x)
# Câu 37
list1 = [1, 2, 3, 4]
list2 = [3, 4, 5, 6]
common_items = list(set(list1) & set(list2))
# Câu 38
lst = [0, 1, 2, 3, 4, 5]
for i in range(0, len(lst)-1, 2):
    lst[i], lst[i+1] = lst[i+1], lst[i]
# Câu 39
lst = [11, 33, 50]
single_int = int(''.join(map(str, lst)))
# Câu 40
words = ["apple", "banana", "apricot", "cherry", "blueberry"]
split_dict = {}
for word in words:
    key = word[0]
    split_dict.setdefault(key, []).append(word)
 # Câu 41
list1, list2, list3 = [], [], []
# Câu 42
list1 = ['a', 'b', 'c', 'd', 'e', 'f']
list2 = ['a', 'b', 'c', 'g', 'h']
missing = [x for x in list1 if x not in list2]
additional = [x for x in list2 if x not in list1]
# Câu 43
lst = [1, 2, 3]
a, b, c = lst
# Câu 44
groups = [[i, i + 1, i + 2, i + 3, i + 4] for i in range(1, 21, 5)]
# Câu 45
pairs = [(1, 2), (3, 4), (2, 1)]
unique_sorted = sorted(set([item for pair in pairs for item in pair]))
# Câu 46
lst = [10, 11, 12, 13, 14, 15]
odd_items = [x for x in lst if x % 2 != 0]
# Câu 47
lst = [1, 2, 3]
element = 0
new_lst = []
for x in lst:
    new_lst.append(element)
    new_lst.append(x)
# Câu 48
nested_list = [[1, 2], [3, 4], [5, 6]]
for sub in nested_list:
    print(sub)
# Câu 49
colors = ["Black", "Red", "Maroon", "Yellow"]
codes = ["#000000", "#FF0000", "#800000", "#FFFF00"]
list_of_dicts = [{"color_name": c, "color_code": code} for c, code in zip(colors, codes)]
# Câu 50
nested_dicts = [{"name": "John", "age": 25}, {"name": "Jane", "age": 20}, {"name": "Doe", "age": 30}]
sorted_dicts = sorted(nested_dicts, key=lambda x: x["age"])
# Câu 51
lst = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n']
n = 3
split_lists = [lst[i::n] for i in range(n)]
# Câu 52
color1 = ["red", "orange", "green", "blue", "white"]
color2 = ["black", "yellow", "green", "blue"]
diff1 = [x for x in color1 if x not in color2]
diff2 = [x for x in color2 if x not in color1]

