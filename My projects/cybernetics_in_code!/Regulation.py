class Regulation:
    # now here we can have all the variety!
    def __init__(self):
        self.actions = {
            "increase_energy": self.increase_energy,
            "increase_temperature": self.increase_temperature,
            "increase_stress": self.increase_stress,
            "increase_stability": self.increase_stability,
            "decrease_energy": self.decrease_energy,
            "decrease_temperature": self.decrease_temperature,
            "decrease_stress": self.decrease_stress,
            "decrease_stability": self.decrease_stability,
        }

    def increase_energy(self, system):
        system.variable["energy"] = system.variable["energy"] + 1

    def increase_temperature(self, system):
        system.variable["temperature"] = system.variable["temperature"] + 1

    def increase_stress(self, system):
        system.variable["stress"] = system.variable["stress"] + 1

    def increase_stability(self, system):
        system.variable["stability"] = system.variable["stability"] + 1

    def decrease_energy(self, system):
        system.variable["energy"] = system.variable["energy"] - 1

    def decrease_temperature(self, system):
        system.variable["temperature"] = system.variable["temperature"] - 1

    def decrease_stress(self, system):
        system.variable["stress"] = system.variable["stress"] - 1

    def decrease_stability(self, system):
        system.variable["stability"] = system.variable["stability"] - 1

    def apply_action(self, action_name, system):
        self.actions[action_name](system)

    def action_names(self):
        return list(self.actions.keys())
