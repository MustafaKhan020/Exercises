from time import *
current_year = localtime().tm_year

question = input("write your name and age in this format: Name, Age  ").strip()
name, age = question.split(", ")
age = int(age)
birth_year = current_year - age
print(f"Hello {name.capitalize()}, you were born in {birth_year}.")