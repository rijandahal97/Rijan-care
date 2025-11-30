import sys
from read import display_products
from operations import sell_products, restock_products


def main_menu():
    
  
    """Display main menu and handle user choices"""
    while True:
        print("\nWeCare Skin Care System")
        print("1. View Products")
        print("2. Sell Products")
        print("3. Restock Products")
        print("4. Exit")
        
        choice = input("Enter your choice (1-4): ").strip()
        
        if choice == "1":
            display_products()
        elif choice == "2":
            customer_name = input("Enter customer name: ").strip()
            sell_products(customer_name)
        elif choice == "3":
            supplier_name = input("Enter supplier name: ").strip()
            restock_products(supplier_name)
        elif choice == "4":
            print("Thank you for using WeCare System!")
            sys.exit()
        else:
            print("Invalid choice. Please try again.")

if __name__ == "__main__":
    main_menu()
