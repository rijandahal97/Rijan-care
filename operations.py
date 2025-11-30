from write import generate_invoice, generate_restock_invoice

def sell_products(customer_name):
    """Handle product selling process"""
    products = get_products()
    if not products:
        return
        
    cart = []
    total = 0
    
    while True:
        display_products()
        print("\nCurrent Cart Total: Rs", total)
        
        product_name = input("\nEnter product name to sell (or 'done' to finish): ").strip()
        if product_name.lower() == 'done':
            break
            
        found = False
        for i, product in enumerate(products):
            if product_name.lower() == product[0].lower():
                try:
                    qty = int(input(f"Enter quantity for {product[0]}: ").strip())
                    if qty <= 0:
                        print("Quantity must be positive!")
                        continue
                        
                    stock = int(product[2])
                    if qty > stock:
                        print(f"Only {stock} available in stock!")
                        continue
                        
                    # Calculate free items (buy 3 get 1 free)
                    free = qty // 3
                    total_qty = qty + free
                    
                    if total_qty > stock:
                        print(f"Not enough stock including free items! Max available: {stock}")
                        continue
                        
                    # Update stock
                    products[i][2] = str(stock - total_qty)
                    
                    # Add to cart
                    price = int(product[3]) * 2  # Selling price
                    item_total = price * qty  # Customer pays only for purchased items
                    cart.append({
                        'name': product[0],
                        'brand': product[1],
                        'qty': qty,
                        'free': free,
                        'price': price,
                        'total': item_total
                    })
                    total += item_total
                    found = True
                    break
                    
                except ValueError:
                    print("Invalid quantity! Please enter a number.")
                    continue
                    
        if not found:
            print("Product not found! Please check the name.")
            
    if cart:
        update_products(products)            
        generate_invoice(customer_name, cart, total)
        print("\nSale completed! Invoice generated.")

def restock_products(supplier_name):
    """Handle product restocking process"""
    products = get_products()
    if not products:
        return
        
    restock_items = []
    total_cost = 0
    
    while True:
        display_products()
        print("\nCurrent Restock Total: Rs", total_cost)
        
        product_name = input("\nEnter product name to restock (or 'done' to finish): ").strip()
        if product_name.lower() == 'done':
            break
            
        found = False
        for i, product in enumerate(products):
            if product_name.lower() == product[0].lower():
                try:
                    qty = int(input(f"Enter quantity for {product[0]}: ").strip())
                    if qty <= 0:
                        print("Quantity must be positive!")
                        continue
                        
                    # Get new cost if changed
                    new_cost = input(f"Enter new cost (current: Rs{product[3]}) or press enter to keep same: ").strip()
                    cost = new_cost if new_cost else product[3]
                    
                    # Update product
                    products[i][2] = str(int(product[2]) + qty)
                    products[i][3] = cost
                    
                    # Add to restock list
                    item_cost = int(cost) * qty
                    restock_items.append({
                        'name': product[0],
                        'brand': product[1],
                        'qty': qty,
                        'cost': cost,
                        'total': item_cost
                    })
                    total_cost += item_cost
                    found = True
                    break
                    
                except ValueError:
                    print("Invalid input! Please enter numbers only.")
                    continue
                    
        if not found:
            print("Product not found! Adding as new product.")
            try:
                brand = input("Enter brand: ").strip()
                qty = int(input("Enter quantity: ").strip())
                cost = int(input("Enter cost per item: ").strip())
                origin = input("Enter country of origin: ").strip()
                
                # Add new product
                new_product = [product_name, brand, str(qty), str(cost), origin]
                products.append(new_product)
                
                # Add to restock list
                item_cost = cost * qty
                restock_items.append({
                    'name': product_name,
                    'brand': brand,
                    'qty': qty,
                    'cost': cost,
                    'total': item_cost
                })
                total_cost += item_cost
                
            except ValueError:
                print("Invalid input! Product not added.")
                continue
                
    if restock_items:
        update_products(products)
        generate_restock_invoice(supplier_name, restock_items, total_cost)
        print("\nRestock completed! Invoice generated.")

def get_products():
    """Read products from file (shared with read.py)"""
    try:
        with open("products.txt", "r") as file:
            return [line.strip().split(", ") for line in file]
    except FileNotFoundError:
        print("Error: products.txt file not found!")
        return []
    except Exception as e:
        print(f"Error reading products: {e}")
        return []

def update_products(products):
    """Update products file"""
    try:
        with open("products.txt", "w") as file:
            for product in products:
                file.write(", ".join(product) + "\n")
    except Exception as e:
        print(f"Error updating products: {e}")

def display_products():
    """Display products briefly (shared with read.py)"""
    products = get_products()
    if not products:
        return
        
    print("\nAvailable Products:")
    print("{:<20} {:<10}".format("Product", "Stock"))
    print("-" * 30)
    for product in products:
        print("{:<20} {:<10}".format(product[0], product[2]))