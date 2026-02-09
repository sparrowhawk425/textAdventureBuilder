

def main():
    while True:
        inpt = input("Are you done? [y/n]")
        if inpt == "yes" or inpt == "y":
            print("I guess we're done here!")
            break
        print("Let's keep going...")


if __name__ == "__main__":
    main()
