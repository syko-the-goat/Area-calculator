import math

print('==================')
print('Area Calculator')
print('==================')

print('1) Triangle')
print('2) Rectangle')
print('3) Square')
print('4) Circle')
print('5) Quit')

choice = int(input('Enter your choice (1-5): '))

if choice == 1:
    base = float(input('Enter the base of the triangle: '))
    height = float(input('Enter the height of the triangle: '))
    area = 0.5 * base * height
    print(f'The area of the triangle is {area:.2f}')
elif choice == 2:
    length = float(input('Enter the length of the rectangle: '))
    width = float(input('Enter the width of the rectangle: '))
    area = length * width
    print(f'The area of the rectangle is {area:.2f}')
elif choice == 3:
    side = float(input('Enter the side of the square: '))
    area = side * side
    print(f'The area of the square is {area:.2f}')
elif choice == 4:
    radius = float(input('Enter the radius of the circle: '))
    area = math.pi * radius * radius
    print(f'The area of the circle is {area:.2f}')
elif choice == 5:
    print('Exiting the program.')