class ATM:
    def __init__(self):
        self.userslist = list()
        self.usercash = list()

    def AccessATM(self):

        endATM = False
        while not endATM:
            print("Please select one of the options below: ")
            print("1. Create a new account")
            print("2. Login to account")
            print("3. Exit")
            choice = int(input("Your Choice --> "))

            if choice == 1:
                self.RegisterUser()
            elif choice == 2:
                self.LoginUser()
            else:
                endATM = True

        print("Thank you for using our service !!")

    def RegisterUser(self):
        PIN = int(input("Please Enter Your 4 DIGIT PIN: "))
        self.userslist.append(PIN)
        self.usercash.append(0)

    def LoginUser(self):
        PIN = int(input("Please Enter Your 4 DIGIT PIN: "))

        pin_found = False
        index = 0
        for pins in self.userslist:
            if pins == PIN:
                pin_found = True
                index = self.userslist.index(PIN)

        if not pin_found:
            print("Invalid PIN, please try again or register a new PIN")
        else:
            endtransaction = False
            while not endtransaction:
                print("Please Select one of the options below: ")
                print("1. Deposit Cash")
                print("2. Withdraw Cash")
                print("3. View cash")
                print("4. End Transaction")
                choice = int(input("Enter your choice --> "))

                if choice == 1:
                    self.depositCash(index)
                elif choice == 2:
                    self.withdrawCash(index)
                elif choice == 3:
                    self.displayInfo(index)
                else:
                    endtransaction = True

    def depositCash(self, index):
        amount = int(input("Enter amount: "))
        self.usercash[index] += amount

    def withdrawCash(self, index):
        amount = int(input("Enter amount: "))
        if amount > self.usercash[index]:
            print("Invalid Amount, please try again")
        else:
            self.usercash[index] -= amount

    def displayInfo(self, index):
        print("===================")
        print(f"ATM PIN: {self.userslist[index]}")
        print(f"CASH   : {self.usercash[index]}")
        print("===================")


atm = ATM()

atm.AccessATM()


