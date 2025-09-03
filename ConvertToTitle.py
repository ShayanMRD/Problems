def ConvertToTitle(number):
    strings = []
    while number > 0:
        number -= 1
        strings.append(chr(number%26+ord('A')))
        number //= 26
    return ''.join(strings[::-1])

Num = int(input("Number = "))
print(ConvertToTitle(Num))