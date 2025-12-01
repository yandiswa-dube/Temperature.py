# temperature_converter.py

def to_celsius(f):
    return (f - 32) * 5 / 9

def to_fahrenheit(c):
    return (c * 9 / 5) + 32

def main():
    print("--- Temperature Converter ---")
    temp = float(input("Enter temperature: "))
    print("Convert to:\n1. Celsius\n2. Fahrenheit")
    choice = input("Select (1 or 2): ")

    if choice == "1":
        print(f"Result: {to_celsius(temp):.2f} °C")
    elif choice == "2":
        print(f"Result: {to_fahrenheit(temp):.2f} °F")
    else:
        print("Invalid selection")

if __name__ == "__main__":
    main()