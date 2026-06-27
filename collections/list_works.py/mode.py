numbers=[1,2,3,2,4]
max_digit_count=numbers.count(numbers[0])
max_frequent_number=numbers[0]
for num in numbers:
    if numbers.count(num)>max_frequent_number:
        max_frequent_count=numbers.count(num)
        max_frequent_number=(num)
print(",mode=",max_frequent_number)