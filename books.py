import matplotlib.pyplot as plt

fiction_prices = [250, 320, 280, 500, 450, 300, 400, 380]
non_fiction_prices = [200, 450, 350, 420, 500, 280, 460, 490]

categories = [fiction_prices, non_fiction_prices]
colors = ['#6FA8DC', '#F4A582']
labels = ['Fiction', 'Non-Fiction']
bins = [200, 300, 400, 500]
plt.title("Bookstore Price Distribution")
plt.xlabel("Number of Books")
plt.ylabel("Book Price Range (₹)")

plt.hist(categories, bins=bins, rwidth=0.95, color=colors, label=labels, orientation='horizontal')
plt.legend()
plt.show()