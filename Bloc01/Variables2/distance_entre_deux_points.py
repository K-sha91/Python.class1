import math
x1 = float(input("x1 : "))
y1 = float(input("y1 : "))
x2 = float(input("x2 : "))
y2 = float(input("y2 : "))
dx = x2 - x1
dy = y2 - y1
distance = math.sqrt(dx ** 2 + dy ** 2)
print(f"Distance: {distance:.2f}")
# (x_2 - x_1)^2 + (y_2 - y_1)^2
