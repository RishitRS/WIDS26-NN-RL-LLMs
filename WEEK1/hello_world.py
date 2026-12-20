def main():
    # output using function
    name = input("what is your name? ").strip().title()
    hello(name)

    # output without argument
    hello()


# creat function
def hello(to="world"):
    print("hello,", to)

main()