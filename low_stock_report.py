from Product import Product
import csv

# This method will be used to print a report to the user to view products that are at or below 
# the reorder point.  The products are ordered by priority, and the priority is figured
# by a percentage that is figured by taking the current quantity and dividing it by the reorder
# point.  The products are order from lowest percentage to the highest.

# Helper function
# The get priority gets the percentage risk of going out of stock on the product.  The lower the percentage,
# the higher the risk is of going out of stock.  For example, Apples with 1 item in stock and a reorder point
# of 10 has a percentage of 10% and Oranges also with 1 item in stock and a reorder point of 20 has a percentage
# of 5% so Oranges has a higher out of stock risk and should be above Apples.  If the percentages tie, 
# for example Oranges has 2 items in stock and a percentage of 10%, since Oranges has a higher reorder point the
# Oranges would be placed ahead of Apples
def get_priority(product):
    priority = 0 if product.quantity == 0 else product.quantity / product.reorder_point
    return (priority, -product.reorder_point)

def low_stock_report(list_of_products):
    # Empty list to hold the products being returned
    products_to_return = []

    # Loop through all of the products grabbing the ones that are at or below the reorder point
    for product in list_of_products:
        if product.quantity <= product.reorder_point:
            products_to_return.append(product)

    # Sort the products by priority
    products_to_return.sort(key=get_priority)

    return products_to_return

# Reads the products.csv file into the program
def read_products_csv(filepath):
    products = []
    with open(filepath, mode="r", newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)
        for row in reader:
            products.append(
                Product(
                    name=row["name"],
                    quantity=int(row["quantity"]),
                    reorder_point=int(row["reorder_point"])
                )
            )
    return products