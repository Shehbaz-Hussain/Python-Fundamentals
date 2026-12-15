"""Solution 08: Use a module-level constant."""

DISCOUNT_RATE = 0.05
price = 80
discounted_price = price * (1 - DISCOUNT_RATE)

print(f"Discounted price: {discounted_price:.2f}")
