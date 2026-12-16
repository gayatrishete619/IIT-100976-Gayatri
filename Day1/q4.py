import math


def cube_volume(side):
  return side**3


def cuboid_volume(length, width, height):
  return length * width * height


def sphere_volume(radius):
  return (4 / 3) * math.pi * (radius**3)


def cylinder_volume(radius, height):
  return math.pi * (radius**2) * height


def cone_volume(radius, height):
  return (1 / 3) * math.pi * (radius**2) * height


length = float(input("Enter the length: "))

print("\nChoose a shape to calculate volume:")
print("1. Cube (using length as side)")
print("2. Cuboid (using length + width & height)")
print("3. Sphere (using length as radius)")
print("4. Cylinder (using length as radius + height)")
print("5. Cone (using length as radius + height)")

choice = input("Enter choice (1-5): ")

if choice == "1":
  print(f"Cube Volume: {cube_volume(length):.2f}")

elif choice == "2":
  width = float(input("Enter the width: "))
  height = float(input("Enter the height: "))
  print(f"Cuboid Volume: {cuboid_volume(length, width, height):.2f}")

elif choice == "3":
  print(f"Sphere Volume: {sphere_volume(length):.2f}")

elif choice == "4":
  height = float(input("Enter the height: "))
  print(f"Cylinder Volume: {cylinder_volume(length, height):.2f}")

elif choice == "5":
  height = float(input("Enter the height: "))
  print(f"Cone Volume: {cone_volume(length, height):.2f}")

else:
  print("Invalid choice! Please select a number between 1 and 5.")