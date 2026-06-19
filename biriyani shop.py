class restarunt:
    def __init__(self):
        print("Welcome to python hotel")
    def biriyani(self):
        print("__menu__")
        print("1,chicken biriyani")
        print("2,mutton biriyani")
        print("3,beef biriyani")
        self.A = input("what you need:")
    def amount(self):
        if self.A == "1,chicken biriyani":
            print("price :784")   
        elif self.A == "2,mutton biriyani":
            print("price : 936")
        elif self.A == "3,beef biriyani":
            print("price: 897")
        else:
            print("invalid choice")

restarunt1 = restarunt()
restarunt1.biriyani()
restarunt1.amount()