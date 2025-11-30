def get_products():
    """Read products from file and return as list"""
    try:
        with open("products.txt", "r") as file:
            return [line.strip().split(", ") for line in file]
    except FileNotFoundError:
        print("Error: products.txt file not found!")
        return []
    except Exception as e:
        print(f"Error reading products: {e}")
        return []

def display_products():
    """Display all products in a formatted way"""
    products = get_products()
    if not products:
        return
        
    print("\n{:<20} {:<15} {:<10} {:<10} {:<15}".format(
        "Product", "Brand", "Stock", "Price", "Origin"))
    print("-" * 70)
    
    for product in products:
        name, brand, stock, cost, origin = product
        selling_price = int(cost) * 2  # 200% markup
        print("{:<20} {:<15} {:<10} {:<10} {:<15}".format(
            name, brand, stock, f"Rs{selling_price}", origin))