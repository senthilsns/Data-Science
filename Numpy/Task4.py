import numpy as np

# Task 7

sales = np.array([1200, 1500, 900, 2000, 1800, 1700, 1600])
days = np.array(["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"])


print("*" * 40)
total = np.sum(sales)
print("Total weekly sales: ",total)

avg = np.mean(sales)
print(f"Average daily sales: {avg:.2f}", )


# Highest and lowest sales day
highest_sale = days[np.argmax(sales)]
print(f"Highest sale day: {highest_sale} amount:{np.max(sales)}")

lowest_sale = days[np.argmin(sales)]
print(f"Lowest sale day: {lowest_sale} amount:{np.min(sales)}")


stdd = np.std(sales)
print(f"Standard deviation of sales: {stdd:.2f}")

above_avg = days[sales > avg]
print("Sales were Above Average :" ,above_avg )


