import low_stock_report as lsr

def main():
    products = lsr.read_products_csv("products.csv")
    report = lsr.low_stock_report(products)

    print("--------Low Stock Report--------")
    for item in report:
        print(f"{item.name}: {item.quantity} in stock (Reorder point: {item.reorder_point})")

if __name__ == "__main__":
    main()