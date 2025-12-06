# -*- coding: utf-8 -*-
"""
Created on Sat Dec  6 09:59:23 2025

@author: safar
"""

#acct class
class Account:
    def __init__(self, account_id, first_name, last_name, email):
        self._account_id = account_id
        self._first_name = first_name
        self._last_name = last_name
        self._email = email

#getters
    def get_account_id(self):
        return self._account_id

    def get_first_name(self):
        return self._first_name

    def get_last_name(self):
        return self._last_name

    def get_email(self):
        return self._email

#setters
    def set_first_name(self, name):
        self._first_name = name

    def set_last_name(self, name):
        self._last_name = name

    def set_email(self, email):
        self._email = email

    def __str__(self):
        return (
            f"Account ID: {self._account_id}\n"
            f"Name      : {self._first_name} {self._last_name}\n"
            f"Email     : {self._email}"
        )

#bidding class

class Bidding:
    def __init__(self, stock_name, bidding_price, amount, user_id):
        self._stock_name = stock_name
        self._bidding_price = bidding_price
        self._amount = amount
        self._user_id = user_id


#asking class

class Asking:
    def __init__(self, stock_name, asking_price, amount, user_id):
        self._stock_name = stock_name
        self._asking_price = asking_price
        self._amount = amount
        self._user_id = user_id


#main class

class StockExchangeSystem:
    def __init__(self):
        self._accounts = {}          
        self._next_account_id = 1   

        # will be used in pt 3 and pt 4:
        # note: store all Bidding objects inside self._bids pls
        # note: store all Asking objects inside self._asks pls
        self._bids = []
        self._asks = []

    def run(self):
        while True:
            self._print_menu()
            choice = input("Enter your choice (a/b/c/d): ").lower().strip()

            if choice == "a":
                self._create_account()   
            elif choice == "b":
                self._handle_bidding()   
            elif choice == "c":
                self._handle_asking()    
            elif choice == "d":
                print("Exiting program...")
                break
            else:
                print("Invalid choice. Try again.")

    def _print_menu(self):
        print("\n=== Automated Stock Exchange System ===")
        print("a. Create an account")
        print("b. Make a Stock Bidding")
        print("c. Make a Stock Asking")
        print("d. Exit the program")

#pt 2: create acct

    def _create_account(self):
        print("\n Create New Account")

        first = input("Enter first name: ").strip()
        last = input("Enter last name: ").strip()
        email = input("Enter email address: ").strip()

        if first == "" or last == "" or email == "":
            print("All fields are required. Account NOT created.")
            return

        account_id = self._next_account_id
        self._next_account_id += 1

        new_acc = Account(account_id, first, last, email)

        self._accounts[account_id] = new_acc

        print("\nAccount successfully created!")
        print("-------------------------------")
        print(new_acc)
        print("-------------------------------")



    def _handle_bidding(self):
       print("\n--- Create a New Bid ---")

       stock = input("Enter the stock name: ").strip()
       try:
           price = float(input("Enter bidding price: "))
           amount = int(input("Enter amount: "))
           user_id = int(input("Enter your Account ID: "))
       except ValueError:
           print("Your input is invalid . Bidding cancelled.")
           return


       if user_id not in self._accounts:
           print("ERROR: The account ID does not exist. Bid cancelled.")
           return


       new_bid = Bidding(stock, price, amount, user_id)
       self._bids.append(new_bid)

       print(f"Bid created successfully for {stock}!")



       self._match_orders(stock)

       def _handle_asking(self):
           print("\n--- Create a New Ask ---")

           stock = input("Enter stock name: ").strip()
           try:
               price = float(input("Enter asking price: "))
               amount = int(input("Enter amount: "))
               user_id = int(input("Enter your Account ID: "))
           except ValueError:
               print("Your input is invalid . Asking cancelled.")
               return


           if user_id not in self._accounts:
               print("ERROR: The account ID does not exist. Asking cancelled.")
               return


           new_ask = Asking(stock, price, amount, user_id)
           self._asks.append(new_ask)

           print(f"Ask created successfully for {stock}!")



           self._match_orders(stock)

    def _handle_asking(self):
       def _handle_asking(self):
           print("\n--- Create a New Ask ---")

           stock = input("Enter stock name: ").strip()
           try:
               price = float(input("Enter asking price: "))
               amount = int(input("Enter amount: "))
               user_id = int(input("Enter your Account ID: "))
           except ValueError:
               print("Your input is invalid . Asking cancelled.")
               return


           if user_id not in self._accounts:
               print("ERROR: The account ID does not exist. Asking cancelled.")
               return


           new_ask = Asking(stock, price, amount, user_id)
           self._asks.append(new_ask)

           print(f"Ask created successfully for {stock}!")


    def get_account(self, acc_id):
        return self._accounts.get(acc_id)


def _match_orders(self, stock):

    bids = []
    asks = []

    for b in self._bids:
        if b._stock_name == stock:
            bids.append(b)

    for a in self._asks:
        if a._stock_name == stock:
            asks.append(a)


    if len(bids) == 0 or len(asks) == 0:
        return


    top_bid = bids[0]
    for b in bids:
        if b._bidding_price > top_bid._bidding_price:
            top_bid = b


    top_ask = asks[0]
    for a in asks:
        if a._asking_price < top_ask._asking_price:
            top_ask = a


    if top_bid._bidding_price >= top_ask._asking_price:

        orders_executed = min(top_bid._amount, top_ask._amount)
        print(f"{orders_executed} order(s) successfully executed at {top_bid._bidding_price}")


        if top_bid._amount == top_ask._amount:
            self._bids.remove(top_bid)
            self._asks.remove(top_ask)


        elif top_ask._amount > top_bid._amount:
            top_ask._amount -= orders_executed
            self._bids.remove(top_bid)


        else:
            top_bid._amount -= orders_executed
            self._asks.remove(top_ask)



#start

def main():
    system = StockExchangeSystem()
    system.run()


if __name__ == "__main__":
    main()


