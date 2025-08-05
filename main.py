def power8(number):
    count = 0
    if number > 0 and (number & (number - 1)) == 0:
        while number > 1:
            number >>= 1
            count += 1
        return (count % 3) == 0
    return False

number = int(input("enter the number:  "))
if power8(number):
    print(f"{number} is a power of 8")
else:
    print(f"{number} is not a power of 8")
