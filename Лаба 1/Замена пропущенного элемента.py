numbers = [2, -93, -2, 8, None, -44, -1, -85, -14, 90, -22, -90, -100, -8, 38, -92, -45, 67, 53, 25]
missing_index = numbers.index(None)
numbers_s = numbers[0:missing_index] + numbers[missing_index+1:]
numbers[missing_index] = sum(numbers_s) / (len(numbers_s) +1)
print("Измененный список:", numbers)
