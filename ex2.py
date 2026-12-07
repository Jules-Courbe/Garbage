#!/usr/bin/env  python3

import math


def parser(pos: str) -> tuple[float, float, float] | None:
    position: list[float] = []
    string_tmp: str = ""
    count: int = 0
    for char in pos:
        if char == ',':
            try:
                position = position + [float(string_tmp)]
                string_tmp = ""
                count += 1
            except ValueError:
                message = f"Error on parameter '{string_tmp}':"
                message += "could not convert string to float: 'abc'"
                print(message)
                return None
        elif char not in "0123456789+-,. ":
            print("Invalid syntax")
            return None
        elif char != ' ':
            string_tmp += char
    try:
        position = position + [float(string_tmp)]
        string_tmp = ""
        count += 1
    except ValueError:
        message = f"Error on parameter '{string_tmp}':"
        message += f"could not convert string to float: '{string_tmp}'"
        print(message)
        return None
    if count != 3:
        print("Invalid syntax")
        return None
    print(position)
    return (position)
        
def calcul(x1: float, x2: float, y1: float, y2: float, z1: float, z2: float) -> None:
    math.sqrt((x2-x1)**2 + (y2-y1)**2 + (z2-z1)**2)


def get_player_pos() -> int | tuple[str, None]:
    while True:
        pos = input("Enter new coordinates as floats in format 'x,y,z':")
        res = parser(pos)
        if res is not None:
            return res


def main() -> None:
    print("=== Game Coordinate System ===\n")
    print("Get a first set of coordinatess")
    get_player_pos()
    print("Get a second set of coordinates")



if __name__ == "__main__":
    main()
