class  Temp_Converter:

    def c_to_f(self, c):
        return (c * 9 / 5) + 32

    def f_to_c(self, f):
        return (f - 32) * 5 / 9

if __name__ == '__main__':
    type = input("Chosse Type (C->F) = 1 or (F->C) = 2 :- ")

    if type not in ("1", "2"):
        print("Invalid choice!")
    else:
        try:
            if type == "1":
                temp = float(input("Write Celsius Temperature: "))
            else:
                temp = float(input("Write Fahrenheit Temperature: "))
        except ValueError:
            print("Invalid! Temperature Must be a number.")
            exit()
        converter = Temp_Converter()

        if type == "1":
            result = converter.c_to_f(temp)
            print(f"{temp}°C = {result:.2f}°F")

        elif type == "2":
            result = converter.f_to_c(temp)
            print(f"{temp}°F = {result:.2f}°C")

