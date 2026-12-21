# Constants
EXPECTED_BAKE_TIME = 40
PREPARATION_TIME = 2


# Function 1
def bake_time_remaining(elapsed_bake_time):
    """Calculate the remaining bake time."""

    return EXPECTED_BAKE_TIME-elapsed_bake_time


# Function 2
def preparation_time_in_minutes(number_of_layers):
    """Calculate the preparation time."""

    return PREPARATION_TIME*number_of_layers


# Function 3
def elapsed_time_in_minutes(number_of_layers, elapsed_bake_time):
    """Calculate the total elapsed time."""

    return preparation_time_in_minutes(number_of_layers)+elapsed_bake_time

print(bake_time_remaining(15))
print(preparation_time_in_minutes(4))
print(elapsed_time_in_minutes(4,15))