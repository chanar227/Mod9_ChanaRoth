# Chana Roth
# MCON 141 - Little Bookshop

#Pseudocode:
# 1) Three lists in main = books, basket, sales_history. Run while loop to print menu and process what user wants until they exit.

# 2) In menu loop: print 10 options, get user input, use if statments to call matching functions and handle bad inputs smoothly.

# 3) Purchases: Check basket, if not empty = print items and count. loop through basket to append function sale_history. Print total count suing len(basket), empty basket with a while loop and .pop(), display thank you message.

# 4) Functions:
# - show_books(books) - returns none
# - add_books(books) - returns none
# - search_books(books) - returns none
# - add_to_basket(books, basket) - returns none
# - remove_from_basket(basket) - returns none
# - show_basket(basket) - returns none
# - complete_purchase(basket, sales_history) - returns none
# - show_sales_report(sales_history) - returns int (for number of copies sold.)
# - start_new_customer(basket) - returns none
# - main() - returns none
# ===================================================


def show_books(books):
    print("\nAVAILABLE BOOKS:")
    print("======================")
    #handle an empty shop.
    if len(books) == 0:
        print("We are sorry, the shop has no books available at the moment.")
    else:
        #display each titl in bookshop numbered starting from one.
        number = 1
        for title in books:
            print(f"{number}) {title}")
            number += 1

    print(f"Total Titles: {len(books)}")


def add_books(books):
    title = input("Enter the new book title: ").strip()
#reject empty spaces.
    if title == "":
        print("Error: Please enter a book title. This field cannot be empty.")
    else:
        #check for doubles
        exists = False
        for book in books:
            if book.lower() == title.lower():
                exists = True

        if exists:
            print(f"Error: {title} is already in the bookshop.")
        else:
            books.append(title)
            print(f"Your book choice, {title}, has been added to the bookshop.")


def search_books(books):
    title = input("Enter book title you want to search for: ").strip()

    #check if book exists and case-sensitivity.
    exists = False
    for book in books:
        if book.lower() == title.lower():
            exists = True
    if exists:
        print(f"{title} is available in the bookshop.")

    else:
        print(f"We are sorry, but {title} was not found in our bookshop.")


def add_to_basket(books, basket):
    title = input("Enter the book title you would like to add to your basket: ").strip()

    #check if shop carries book before adding to basket.
    exists = False
    for book in books:
        if book.lower() == title.lower():
            exists = True
            basket.append(book)
            print(f"{book} was added to your basket!")

    if not exists:
        print(f"We are sorry but, {title} is not available in the bookshop.")


def remove_from_basket(basket):
    if len(basket) == 0:
        print("Your basket is already empty.")
        return

    title = input("Enter the book title you want to remove from your basket: ").strip()

    #Remove only requested copy and end loop.
    exists = False
    for item in basket:
        if item.lower() == title.lower():
            exists = True
            basket.remove(item)
            print(f"One copy of {item} has been removed from your basket")
            break

    if not exists:
        print(f"{title} is not in your basket.")


def show_basket(basket):
    print("\nYOUR SHOPPING BASKET:")
    if len(basket) == 0:
        print("Your basket is currently empty.")
    else:
        #Display the books in customer's basket.
        number = 1
        for title in basket:
            print(f"{number}. {title}")
            number += 1
        print(f"Total Books: {len(basket)}")


def complete_purchase(basket,sales_history):
    #Catch if basket empty = nothing to purchase.
    if len(basket) == 0:
        print("Your basket is empty, there is nothing there to purchase.")
        return
    print("\n=====================")
    print("  PURCHASE SUMMARY:  ")
    print("=====================")

    #Record bought books in sales_history.
    for title in basket:
        print(f"- {title}")
        sales_history.append(title)

    print(f"Total Books Purchased: {len(basket)}")

    #empty basket wiht .pop() and not .clear()
    while len(basket) > 0:
        basket.pop()

    print("Thank you for your purchase! Enjoy your books.")



def show_sales_report(sales_history):
    print("\n======================")
    print("     SALES REPORT:   ")
    print("======================")

    if len(sales_history) == 0:
        print("No purchases have been made yet.")
        return

    print(f"Total Books Sold: {len(sales_history)}")
    for title in sales_history:
        print(title)

    #count number copies that were sold of a specific book.
    book_title = input("Enter a title to count: ").strip()
    total = 0
    for title in sales_history:
        if title.lower() == book_title.lower():
            total += 1

    print(f"Copies Sold: {total}")
    return total


def start_new_customer(basket):
    if len(basket) == 0:
        print("Basket is empty. Ready for next customer.")
        return

    #loop until valid yes/no
    while True:
        answer = input("Basket still contains books. Would you like to discard basket? (yes/no): ").strip().lower()

        if answer == "yes":
            while len(basket) > 0:
                basket.pop()
            print("Books in basket have been discarded. Ready for next customer.")
            break
        elif answer == "no":
            print("Current basket will not be discarded.")
            break
        else:
            print("Invalid input. Only enter yes or no.")



def main():

    #Start shop inventory, customer basket, and sales_history
    books = ["Moonlight Tales", "Python Puzzles", "Garden Stories"]
    basket = []
    sales_history = []

    open_shop = True

    #Main menu runs untill user selects. Exit with 10.
    while open_shop:
        print("===================================")
        print("        The Little Bookshop        ")
        print("===================================")
        print()
        print("1. Display available books")
        print("2. Add a new title to the shop ")
        print("3. Search for a book ")
        print("4. Add a book to the basket ")
        print("5. Remove a book from the basket")
        print("6. View the basket")
        print("7. Complete purchase")
        print("8. View sales report")
        print("9. Starts a new customer")
        print("10. Exit")
        print()

        #validate user menu selection is an number between 1-10.
        try:
            choice = int(input("Enter your choice:"))

            if choice < 1 or choice > 10:
                raise ValueError("Choice must be only one of the 10 options above.")

        except ValueError as e:
            print(f"Error: {e}")
            continue

        #User selction to correct function.
        if choice == 1:
            show_books(books)

        elif choice == 2:
            add_books(books)

        elif choice == 3:
            search_books(books)

        elif choice == 4:
            add_to_basket(books, basket)

        elif choice == 5:
            remove_from_basket(basket)

        elif choice == 6:
            show_basket(basket)

        elif choice == 7:
            complete_purchase(basket, sales_history)

        elif choice == 8:
            show_sales_report(sales_history)

        elif choice == 9:
            start_new_customer(basket)

        else:
            print("Hope you enjoyed your visit at The Little Bookshop. Goodbye!")
            open_shop = False


main()






















