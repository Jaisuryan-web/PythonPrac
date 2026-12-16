while True:
    value = input("Enter number (or ! to stop): ")
    if value == "!":
        break
    print(abs(float(value)))