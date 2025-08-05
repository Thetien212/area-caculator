import math
print('1)triangle')
print('2)rectangle')
print('3)circle')
print('4)square')
choice = input('Choose a shape (1-4): ')
if choice == '1':
    base = float(input('Enter the base of the triangle: '))
    height = float(input('Enter the height of the triangle: '))
    area = 0.5 * base * height
    print(f'The area of the triangle is: {area}')
elif choice == '2':
    length = float(input('Enter the length of the rectangle: '))
    width = float(input('Enter the width of the rectangle: '))
    area = length * width
    print(f'The area of the rectangle is: {area}')
elif choice == '3':
    radius = float(input('Enter the radius of the circle: '))
    area = math.pi * radius ** 2
    print(f'The area of the circle is: {area}')
elif choice == '4':
    side = float(input('Enter the side length of the square: '))
    area = side ** 2
    print(f'The area of the square is: {area}')
else:
    print('you are stupid!')