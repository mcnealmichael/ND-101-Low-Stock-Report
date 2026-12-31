import low_stock_report as lsr
from Product import Product

# This test takes in a list of products above the reorder point, should return an empty list
def test_no_products_below_reorder_point():
    # List of products
    products = [
        Product("Mango", 30, 25),
        Product("Oranges", 55, 50)
    ]

    # Call our function 
    result = lsr.low_stock_report(products)

    # Asserts
    assert result == []

# This test takes in an empty list of products, should return an empty list
def test_empty_list_coming_in():
    # Empty list
    products = []

    # Function call
    result = lsr.low_stock_report(products)

    assert result == []

# This test should return products that are exactly at reorder point
def test_products_at_reorder_point():
    # products
    products = [
        Product("Apples", 20, 20),
        Product("Mango", 30, 25),
        Product("Oranges", 55, 50)
    ]

    # Function call
    result = lsr.low_stock_report(products)

    # Assert
    assert result[0] == products[0]

# this test should return a product with a reorder point at 0 with no errors 
def test_products_with_a_zero_reorder_point():
    products = [Product("Apples", 0, 0)]
    
    # Function call
    result = lsr.low_stock_report(products)

    # Assert
    assert result == products

# Ths test should return the products in sorted order
def test_return_products_in_sorted_order():
    # List of products
    products_list = [
        Product("Apples", 45, 50),
        Product("Oranges", 55, 50),
        Product("Pears", 25, 40),
        Product("Pineapple", 0, 20),
        Product("Grapes", 0, 0),
        Product("Strawberries", 25, 25),
        Product("Mango", 30, 25)
    ]

    # Function call
    result = lsr.low_stock_report(products_list)

    # Assert
    assert [(p.name, p.quantity, p.reorder_point) for p in result] == [
                                                                        ("Pineapple", 0, 20),
                                                                        ("Grapes", 0, 0),
                                                                        ("Pears", 25, 40),
                                                                        ("Apples", 45, 50),
                                                                        ("Strawberries", 25, 25)
                                                                    ]
