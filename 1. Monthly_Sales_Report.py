import matplotlib.pyplot as plt

x = [1,2,3,4,5]
y = [10,20,30,40,50]

plt.plot(x,y)
plt.show()

months = ["Jan", "Feb", "Mar", "Apr"]
sales = [10000, 15000, 12000, 18000]

plt.plot(months, sales, marker="o", linestyle="--", color="blue")

plt.title("Sales by Month")
plt.xlabel("Month")
plt.ylabel("Sales")

plt.show()