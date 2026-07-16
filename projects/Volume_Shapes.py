#This function is for the volume of a rectangular prism.
def volume_RectPrism():
    base = float(input('What is the base?'))
    height = float(input('What is the height?'))
    depth = float(input('What is the depth?'))
    units = input('What is the unit?')
    volume = base * height * depth
    print('The volume is ' + str(volume) + ' ' + units + ' cubed' + '.')
#This function is for the volume of a cube.
def volume_Cube():
    base = float(input('What is the base?'))
    units = input('What is the unit?')
    volume = base**3
    print('The volume is ' + str(volume) + ' ' + units + ' cubed' + '.')
#This function is for the volume of a cone.
def volume_Cone():
    radius = float(input('What is the radius?'))
    height = float(input('What is the height?'))
    units = input('What is the unit?')
    volume = 3.14 * radius**2 * (height/3)
    print('The volume is ' + str(volume) + ' ' + units + ' cubed' + '.')
#This function is for the volume of a sphere.
def volume_Sphere():
    radius = float(input('What is the radius?'))
    units = input('What is the unit?')
    volume = 4/3 * 3.14 * radius**3
    print('The volume is ' + str(volume) + ' ' + units + ' cubed' + '.')
#This will allow us to store the code in one 'package' so it can be transported to another file.
def volume():
    option = input("What shape's volume do you want to find? (1.Rect.Prism/2.Cube/3.Cone/4.Sphere)")
    #These statements are to run the code according to the users choice.
    if option == '1':
        volume_RectPrism()
    elif option == '2':
        volume_Cube()
    elif option == '3':
        volume_Cone()
    elif option == '4':
        volume_Sphere()
    else:
        print('Invalid Option.')
        volume()
#Will allow to be imported and run in another file.
if __name__ == "__main__":
    volume()