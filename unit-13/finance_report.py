import math

price = 2000.99

monthly_sales = [5000, 3000, 2535, 1500, 1000, 1200, 1573, 5783, 5464, 1123, 3434, 5600]

print(f"Annual Highest Sales:{max(monthly_sales)}")
print(f"Monthly Lowest Sales: {min(monthly_sales)}")

total_sales = sum(monthly_sales)
print(total_sales)

total_revenue = total_sales * price
print(total_revenue)

average_revenue = total_revenue / len(monthly_sales)
print(average_revenue)

print(f"Total revenue: {total_revenue:,}")
print(f"Monthly Average Revenue: {round(average_revenue, 2)}")
print(f"Monthly Average Revenue: {average_revenue:.2f}")
print(f"Monthly Average Revenue: {round(average_revenue, )}")
print(f"Monthly Average Revenue: {average_revenue:.1f}")

