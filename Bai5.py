import matplotlib.pyplot as plt

sales = {'Laptop': 10, 'Mouse': 50, 'Keyboard': 30}

prices = {'Laptop': 15000000, 'Mouse': 200000, 'Keyboard': 500000}

revenue = {}
total_revenue = 0

for item in sales:
    revenue[item] = sales[item] * prices[item]
    total_revenue += revenue[item]

print("=== DOANH THU TỪNG SẢN PHẨM ===")
for item in revenue:
    print(f"{item}: {revenue[item]:,} VND")

print("\nTỔNG DOANH THU:", f"{total_revenue:,} VND")

products = list(sales.keys())
quantities = list(sales.values())

plt.figure()
plt.bar(products, quantities)

plt.title("Số lượng sản phẩm đã bán")
plt.xlabel("Sản phẩm")
plt.ylabel("Số lượng")

plt.show()