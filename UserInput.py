#User Input program to obtain from the user within a specified ranf
#Coded by Carrar Almoaiber

# User Input program to obtain validated input from the user within a specified range
# Coded by Carrar Almoaiber

class UserInput:
    @staticmethod
    def getInt(prompt, floor, ceiling=None):
        """Obtain an integer within a specified range."""
        while True:
            try:
                v = int(input(prompt))
                if v < floor:
                    print(f"Value {v} is below floor of {floor}")
                elif ceiling is not None and v > ceiling:
                    print(f"Value {v} is above the ceiling of {ceiling}")
                else:
                    return v
            except ValueError as ex:
                print("Illegal input - not an integer. " + str(ex))

    @staticmethod
    def getFloat(prompt, floor, ceiling=None):
        """Obtain a float within a specified range."""
        while True:
            try:
                v = float(input(prompt))
                if v < floor:
                    print(f"Value {v} is below floor of {floor}")
                elif ceiling is not None and v > ceiling:
                    print(f"Value {v} is above the ceiling of {ceiling}")
                else:
                    return v
            except ValueError as ex:
                print("Illegal input - not a float. " + str(ex))

    @staticmethod
    def getValue(prompt, atype="f", floor=None, ceiling=None):

        while True:
            try:
                if atype == "i":
                    v = int(input(prompt))
                elif atype == "f":
                    v = float(input(prompt))
                else:
                    v = input(prompt)

                if floor is not None and v < floor:
                    print(f"Value {v} is below floor of {floor}")
                elif ceiling is not None and v > ceiling:
                    print(f"Value {v} is above the ceiling of {ceiling}")
                else:
                    return v
            except ValueError as ex:
                if atype == "i":
                    print("Illegal input - not an integer. " + str(ex))
                elif atype == "f":
                    print("Illegal input - not a float. " + str(ex))
                else:
                    print("Illegal input. " + str(ex))
