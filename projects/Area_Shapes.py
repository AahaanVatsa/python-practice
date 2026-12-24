# Area of rectangle
def area_Rectangle():
    base = float(input('What is the base?'))
    height = float(input('What is the height?'))
    units = input('What is the unit?')
    area = base * height
    print('The area is ' + str(area) + ' ' + units + ' squared' + '.')
    
# Area of square
def area_Square():
    base = float(input('What is the base?'))
    units = input('What is the unit?')
    area = base * base
    print('The area is ' + str(area) + ' ' + units + ' squared' + '.')
    
# Area of circle
def area_Circle():
    radius = float(input('What is the radius?'))
    units = input('What is the unit?')
    area = 3.14 * radius**2
    print('The area is ' + str(area) + ' ' + units + ' squared' + '.')
    
# Area of triangle
def area_Triangle():
    base = float(input('What is the base?'))
    height = float(input('What is the height?'))
    units = input('What is the unit?')
    area = 1/2 * base * height
    print('The area is ' + str(area) + ' ' + units + ' squared' + '.')
    
# Define area function
def area():
    option = input("What shape's area do you want to find? (1.Rectangle/2.Square/3.Circle/4.Triangle)")
    # User selection
    if option == '1':
        area_Rectangle()
    elif option == '2':
        area_Square()
    elif option == '3':
        area_Circle()
    elif option == '4':
        area_Triangle()
    else:
        print('Invalid Option.')
        area()
        
# Allow code to run
if __name__ == "__main__":
    area()
