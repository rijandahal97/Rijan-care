from datetime import datetime

def generate_invoice(customer_name, cart, total):
    """Generate sales invoice"""
    try:
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        filename = f"sale_invoice_{customer_name}_{timestamp}.txt"
        
        # Calculate VAT
        subtotal = total
        vat_rate = 0.13  # 13% VAT
        vat_amount = round(subtotal * vat_rate, 2)
        final_total = subtotal + vat_amount
        
        # Create invoice content
        invoice_lines = [
            "=" * 50,
            f"{'WeCare Skin Care':^50}",
            f"{'SALES INVOICE':^50}",
            "=" * 50,
            f"Customer: {customer_name}",
            f"Date: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}",
            "-" * 50,
            "{:<20} {:<10} {:<10} {:<10}".format("Product", "Qty", "Free", "Amount"),
            "-" * 50
        ]
        
        for item in cart:
            invoice_lines.append("{:<20} {:<10} {:<10} Rs{:<10}".format(
                item['name'], item['qty'], item['free'], item['total']))
                
        invoice_lines.extend([
            "-" * 50,
            f"{'Subtotal:':<30} Rs{subtotal}",
            f"{'VAT (13%):':<30} Rs{vat_amount}",
            f"{'TOTAL:':<30} Rs{final_total}",
            "=" * 50,
            "Thank you for shopping with WeCare!",
            "=" * 50
        ])
        
        # Write to file
        with open(filename, "w") as file:
            file.write("\n".join(invoice_lines))
            
        # Print to terminal
        print("\n" + "\n".join(invoice_lines) + "\n")
        print(f"Sale invoice saved as {filename}")
        
    except Exception as e:
        print(f"Error generating invoice: {e}")

def generate_restock_invoice(supplier_name, items, total):
    """Generate restock invoice"""
    try:
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        filename = f"restock_invoice_{supplier_name}_{timestamp}.txt"
        
        # Create invoice content
        invoice_lines = [
            "=" * 60,
            f"{'WeCare Skin Care':^60}",
            f"{'RESTOCK INVOICE':^60}",
            "=" * 60,
            f"Supplier: {supplier_name}",
            f"Date: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}",
            "-" * 60,
            "{:<20} {:<15} {:<10} {:<10} {:<10}".format(
                "Product", "Brand", "Qty", "Rate", "Amount"),
            "-" * 60
        ]
        
        for item in items:
            invoice_lines.append("{:<20} {:<15} {:<10} Rs{:<10} Rs{:<10}".format(
                item['name'], item['brand'], item['qty'], item['cost'], item['total']))
                
        invoice_lines.extend([
            "-" * 60,
            f"{'TOTAL COST:':<45} Rs{total}",
            "=" * 60,
            "Thank you for your supply!",
            "=" * 60
        ])
        
        # Write to file
        with open(filename, "w") as file:
            file.write("\n".join(invoice_lines))
            
        # Print to terminal
        print("\n" + "\n".join(invoice_lines) + "\n")
        print(f"Restock invoice saved as {filename}")
        
    except Exception as e:
        print(f"Error generating restock invoice: {e}")