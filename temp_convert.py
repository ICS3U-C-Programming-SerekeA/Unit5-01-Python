# !usr/bin/env python3
# Created by6: sereke asfeday
# Created on: 01, December 2026
# This program asks the user for tempurature in celsius and then it convert it to fahrenheit

# Function to convert celsius to fahrenheit


def fahrenheit_converter():

    user_celsius = float(
        input("Enter the temperature in Celsius to convert to Fahrenheit: ")
    )
    fahrenheit = (user_celsius * 9 / 5) + 32

    print("{}°C is equal to {}°F.".format(user_celsius, fahrenheit))


def main():
    fahrenheit_converter()


if __name__ == "__main__":
    main()
