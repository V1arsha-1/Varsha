#!/bin/bash
#  Temperature Converter: Celsius <-> Fahrenheit

def c_to_f(c):
    return (c * 9/5) + 32

def f_to_c(f):
    return (f - 32) * 5/9

print("Temperature Converter")
print("1. Celsius to Fahrenheit")
print("2. Fahrenheit to Celsius")

choice = input("Enter choice (1 or 2): ")

if choice == '1':
    c = float(input("Enter temperature in Celsius: "))
    print(f"{c}°C = {c_to_f(c):.2f}°F")
elif choice == '2':
    f = float(input("Enter temperature in Fahrenheit: "))
    print(f"{f}°F = {f_to_c(f):.2f}°C")
else:
    print("Invalid choice!")