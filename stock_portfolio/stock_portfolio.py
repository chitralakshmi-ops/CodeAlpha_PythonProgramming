stocks = {
    "AAPL": 180,
    "TSLA": 250,
    "MSFT": 400,
    "GOOGL": 170,
    "AMZN": 200
}
total=0
choice="y"
while choice=="y":
    stock_name=input("Enter stock name ")
    quantity=int(input("Enter stocks quantity "))
    if stock_name in stocks:
        price=stocks[stock_name]
        investment=price*quantity
        total+=investment
    else:
        print("Stock not found")
     choice=input("Do you want to add another stock? (y/n)")

print("Total value = ",total)