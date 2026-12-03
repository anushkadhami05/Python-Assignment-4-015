def largest(numbers):
    big = numbers[0]
    for n in numbers:
        if n > big:
            big = n
    return big


print("Largest:", largest([12, 45, 7, 89, 33]))
