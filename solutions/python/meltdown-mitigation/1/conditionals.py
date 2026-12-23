
# Check if criticality is balanced
def is_criticality_balanced(temperature, neutrons_emitted):
    return temperature < 800 and neutrons_emitted > 500 and temperature * neutrons_emitted < 500000


# Calculate reactor efficiency
def reactor_efficiency(voltage, current, theoretical_max_power):
    generated_power = voltage * current
    efficiency = (generated_power / theoretical_max_power) * 100

    if efficiency >= 80:
        return "green"
    elif efficiency >= 60:
        return "orange"
    elif efficiency >= 30:
        return "red"
    else:
        return "black"


# Check reactor safety status
def fail_safe(temperature, neutrons_produced_per_second, threshold):
    product = temperature * neutrons_produced_per_second

    if product < threshold * 0.9:
        return "LOW"
    elif product >= threshold * 0.9 and product <= threshold * 1.1:
        return "NORMAL"
    else:
        return "DANGER"


# Expected Output
print(is_criticality_balanced(750, 600))          # True
print(reactor_efficiency(100, 10, 1000))           # green
print(fail_safe(100, 10, 1000))                    # NORMAL
