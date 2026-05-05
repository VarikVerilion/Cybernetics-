import random

from Disturbances import Disturbances
from Homeostasis import Homeostasis
from System import System
from Deviation import Deviation
#importing all the info.


def format_disturbance_name(function_name):
    return function_name.replace("_", " ").title()


def format_deviation_report(deviation_report):
    if not deviation_report:
        return "No deviation"

    formatted_changes = []
    for variable_name, details in deviation_report.items():
        formatted_changes.append(
            f"{variable_name}: {details['previous']} -> {details['current']}"
        )
    return ", ".join(formatted_changes)


def format_learning_steps(learning_steps):
    if not learning_steps:
        return "No correction needed"

    formatted_steps = []
    for step in learning_steps:
        result = "solved" if step["solved"] else "improved" if step["improved"] else "failed"
        formatted_steps.append(
            f"{step['source']} used {step['action']} on {step['variable']}: "
            f"{step['before']} -> {step['after']} ({result})"
        )
    return " | ".join(formatted_steps)

def randomize_disturbance(system, disturbance):
    disturbance_options = [
        disturbance.energy_loss,
        disturbance.temperature_loss,
        disturbance.stress_gain,
        disturbance.stability_loss,
    ]

    selected_disturbance = random.choice(disturbance_options)
    selected_disturbance(system)
    return selected_disturbance.__name__


def main():
    #so the main loop has instances of the classes now.
    system = System()
    disturbance = Disturbances()
    homeostasis = Homeostasis()
    deviation = Deviation()
    deviation.observe(system.variable)

    for _ in range(10):
        activated_function = randomize_disturbance(system, disturbance)
        deviation_report = deviation.observe(system.variable)
        learning_steps = homeostasis.respond(system)

        print(f"Disturbance: {format_disturbance_name(activated_function)}")
        print(f"Deviation: {format_deviation_report(deviation_report)}")
        print(f"Correction: {format_learning_steps(learning_steps)}")
        print("-" * 40)
        deviation.observe(system.variable)
        


if __name__ == "__main__":
    main()
