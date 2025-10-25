###
# A program that calculates the volume
# and surface area of ​​a cuboid with sides a, b, and c.
# Read the dimensions of the cuboid from the keyboard.
#
a = input('a=')
b = input('b=')
c = input('c=')
a_lengh = int(a)
b_lengh = int(b)
c_lengh = int(c)
cuboid_volume = a_lengh*b_lengh*c_lengh
cuboid_surface_area = a_lengh*b_lengh * 2 + a_lengh*c_lengh*2 + b_lengh*c_lengh*2
print(cuboid_volume)
print(cuboid_surface_area)
