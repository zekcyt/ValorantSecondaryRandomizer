import random
from enum import Enum
import sys

# Defines lists
agents = ["Reyna", "Jett", "Neon", "Iso", "Clove"]
guns = ["Shorty", "Classic", "Frenzy", "Ghost","Sheriff"]

# Defines values as numerics (probably a workaround)
class AGENTS(Enum):
    Reyna = 0
    Jett = 1
    Neon = 2
    Iso = 3
    Clove = 4

class GUNS(Enum):
    Shorty = 0
    Classic = 1
    Frenzy = 2
    Ghost = 3
    Sheriff = 4



# Randomizes lists
rando_agent = random.randint(0,4)
rando_guns = random.randint(0,4)

agent_choice = int(rando_agent)
gun_choice = int(rando_guns)

# Prints outcome
print("")
print("Agent: " + str(AGENTS(rando_agent)).replace('AGENTS.','') + ".")
print("Gun: " + str(GUNS(rando_guns)).replace('GUNS.','') + ".")




