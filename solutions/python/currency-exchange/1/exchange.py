
# Calculate exchanged currency
def exchange_money(budget, exchange_rate):
    return budget / exchange_rate


# Calculate remaining money
def get_change(budget, exchanging_value):
    return budget - exchanging_value


# Calculate total value of bills
def get_value_of_bills(denomination, number_of_bills):
    return int(denomination * number_of_bills)


# Calculate number of whole bills
def get_number_of_bills(amount, denomination):
    return int(amount // denomination)


# Calculate leftover amount
def get_leftover_of_bills(amount, denomination):
    return amount % denomination


# Calculate maximum exchangeable value
def exchangeable_value(budget, exchange_rate, spread, denomination):
    # Calculate adjusted exchange rate
    adjusted_rate = exchange_rate * (1 + spread / 100)

    # Calculate foreign currency
    foreign_currency = exchange_money(budget, adjusted_rate)

    # Calculate whole bills
    number_of_bills = get_number_of_bills(foreign_currency, denomination)

    # Return total value of whole bills
    return get_value_of_bills(denomination, number_of_bills)


# Expected Output
print(exchange_money(127.5, 1.2))                 # 106.25
print(get_change(127.5, 120.0))                   # 7.5
print(get_value_of_bills(5, 128))                 # 640
print(get_number_of_bills(127.5, 5))              # 25
print(get_leftover_of_bills(127.5, 20))           # 7.5
print(exchangeable_value(127.25, 1.20, 10, 20))   # 80
print(exchangeable_value(127.25, 1.20, 10, 5))    # 95
