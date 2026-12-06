#!/usr/bin/env  python3

import sys


def show_params():
    print("Program name", sys.argv[0])
    if len(sys.argv) > 1:
        print("Total arguments: ", len(sys.argv))
    else:
        print("No arguments provided!")
        print("Total arguments: ", len(sys.argv))


def main():
    show_params()


if __name__ == "__main__":
    main()
