###################  FUNCTIONS ##################
# are of cercle 
r = int(input("give redios: "))
def area_circle(r):
    area = (22/7)*r**2
    return area
print(area_circle(r))

#area if rectangle
l = int(input("give lenth: "))
b = int(input("give bearth: "))
def rectangle_area(l,b):
    rectangle = l*b
    return rectangle
print(rectangle_area(l,b))

########## LAmDA FUNCTINS ####### lamda of even
L1 = [1,2,3,4,4,5,6,6,7,8,8,8,9,45,34,567]
even = lambda n:n%2==0
print(list(filter(even,L1)))

