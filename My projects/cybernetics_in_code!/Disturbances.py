from System import System 
# i want disturbances to inhert or have variables and bound.
# so that the methods can act upon it.
class Disturbances:
    #this system should have the access to the variables from system class. 
    def energy_loss(self, system):
        system.variable["energy"] = system.variable["energy"] - 1

    def temperature_loss(self, system):
        system.variable["temperature"] = system.variable["temperature"] - 1

    def stress_gain(self, system):
        system.variable["stress"] = system.variable["stress"] + 1

    def stability_loss(self, system):
        system.variable["stability"] = system.variable["stability"] - 1
