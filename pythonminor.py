# "Eco-Sim" Evolution Simulator
#     --> Inheritance: A parent Organism class. Plant and Animal inherit from it. Animal can be further split into Herbivore and Carnivore.
#     --> Encapsulation: Hide the energy_level of organisms. It should only decrease over time or increase when they "eat."
#     --> Interaction: A World class that contains a list of all organisms. Every "turn" in a loop, the world calls an act() method on every organism
#     # --> Abstraction: Define an abstract move() method—plants don't move, but animals do.


from abc import ABC, abstractmethod
import random


class Organism(ABC):
    def __init__(self, energy):
        self.__energy_level = energy
        self.alive = True

    def get_energy(self):
        return self.__energy_level

    def _change_energy(self, amount):
        self.__energy_level += amount
        if self.__energy_level <= 0:
            self.die()

    def die(self):
        self.alive = False
        print(f"{self.__class__.__name__} died.")

    @abstractmethod
    def act(self, world):
        pass

    @abstractmethod
    def move(self):
        pass



class Plant(Organism):
    def act(self, world):
        # Plants gain energy over time
        self._change_energy(+2)

    def move(self):
        pass  # Plants don't move



class Animal(Organism):
    def act(self, world):
        self.move()
        self._change_energy(-1)  # energy decreases every turn
        self.eat(world)

    @abstractmethod
    def eat(self, world):
        pass

    def move(self):
        # Simple random movement (placeholder behavior)
        direction = random.choice(["left", "right", "up", "down"])
        print(f"{self.__class__.__name__} moves {direction}")



class Herbivore(Animal):
    def eat(self, world):
        for organism in world.organisms:
            if isinstance(organism, Plant) and organism.alive:
                print("Herbivore eats Plant")
                self._change_energy(+5)
                organism.die()
                break



class Carnivore(Animal):
    def eat(self, world):
        for organism in world.organisms:
            if isinstance(organism, Herbivore) and organism.alive:
                print("Carnivore eats Herbivore")
                self._change_energy(+10)
                organism.die()
                break



class World:
    def __init__(self):
        self.organisms = []

    def add(self, organism):
        self.organisms.append(organism)

    def cleanup(self):
        
        self.organisms = [org for org in self.organisms if org.alive]

    def simulate_turn(self):
        print("\n--- New Turn ---")

        for organism in self.organisms:
            if organism.alive:
                organism.act(self)

        self.cleanup()

        print(f"Remaining organisms: {len(self.organisms)}")
        for org in self.organisms:
            print(f"{org.__class__.__name__} | Energy: {org.get_energy()}")



if __name__ == "__main__":
    world = World()


    for _ in range(3):
        world.add(Plant(random.randint(3, 6)))

    for _ in range(2):
        world.add(Herbivore(random.randint(8, 12)))

    world.add(Carnivore(15))

   
    turns = 2
    for i in range(turns):
        print(f"\n=== Turn {i + 1} ===")
        world.simulate_turn()

        if len(world.organisms) == 0:
            print("All organisms have died. Simulation ends.")
            break