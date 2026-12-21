# Eat ghost when power pellet is active and touching ghost
def eat_ghost(power_pellet_active, touching_ghost):
    return power_pellet_active and touching_ghost


# Score when touching a dot or power pellet
def score(touching_power_pellet, touching_dot):
    return touching_power_pellet or touching_dot


# Lose when touching ghost without power pellet
def lose(power_pellet_active, touching_ghost):
    return not power_pellet_active and touching_ghost


# Win when all dots are eaten and no danger of losing
def win(has_eaten_all_dots, power_pellet_active, touching_ghost):
    return has_eaten_all_dots and (power_pellet_active or not touching_ghost)


print(eat_ghost(True,True))
print(eat_ghost(False,True))

print(score(True,False))
print(score(False,True))

print(lose(False,True))
print(lose(True,True))

print(win(True,False,False))
print(win(False,True,False))