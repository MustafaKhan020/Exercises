question = input("Enter the radius and height of the cylinder separated by a comma: radius, height ").strip()
radius, height = question.split(", ")
print(f"The volume of the cylinder is: {3.14 * (float(radius) ** 2) * float(height)}")