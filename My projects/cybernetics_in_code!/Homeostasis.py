import random

from Regulation import Regulation


class Homeostasis:
    # homeostasis now learns which regulation action works for a condition.
    def __init__(self):
        self.regulation = Regulation()
        self.max_attempts_per_variable = 4

    def _distance_from_bounds(self, system, variable_name):
        value = system.variable[variable_name]
        lower_bound, upper_bound = system.bounds[variable_name]

        if value < lower_bound:
            return lower_bound - value
        if value > upper_bound:
            return value - upper_bound
        return 0

    def _candidate_actions(self, variable_name):
        return [
            f"increase_{variable_name}",
            f"decrease_{variable_name}",
        ]

    def _memory_entry(self, system, condition_key, candidate_actions):
        if condition_key not in system.memory:
            system.memory[condition_key] = {
                "best_action": None,
                "actions": {
                    action_name: {
                        "attempts": 0,
                        "success": 0,
                        "failure": 0,
                        "score": 0,
                    }
                    for action_name in candidate_actions
                },
            }

        return system.memory[condition_key]

    def _choose_action(self, system, condition_key, candidate_actions):
        memory_entry = self._memory_entry(system, condition_key, candidate_actions)
        best_action = memory_entry["best_action"]

        if best_action is not None:
            return best_action, "memory"

        unexplored_actions = [
            action_name
            for action_name in candidate_actions
            if memory_entry["actions"][action_name]["attempts"] == 0
        ]

        if unexplored_actions:
            return random.choice(unexplored_actions), "exploration"

        best_scored_action = max(
            candidate_actions,
            key=lambda action_name: memory_entry["actions"][action_name]["score"],
        )
        return best_scored_action, "memory"

    def _update_memory(
        self,
        system,
        condition_key,
        action_name,
        candidate_actions,
        improved,
        solved,
    ):
        memory_entry = self._memory_entry(system, condition_key, candidate_actions)
        action_stats = memory_entry["actions"][action_name]
        action_stats["attempts"] += 1

        if solved:
            action_stats["success"] += 1
            action_stats["score"] += 2
        elif improved:
            action_stats["success"] += 1
            action_stats["score"] += 1
        else:
            action_stats["failure"] += 1
            action_stats["score"] -= 1

        best_action = max(
            candidate_actions,
            key=lambda candidate: memory_entry["actions"][candidate]["score"],
        )

        if memory_entry["actions"][best_action]["score"] > 0:
            memory_entry["best_action"] = best_action
        else:
            memory_entry["best_action"] = None

    def respond(self, system):
        learning_steps = []

        for variable_name in system.variable:
            attempts = 0

            while (
                system.variable_status(variable_name) != "in_bounds"
                and attempts < self.max_attempts_per_variable
            ):
                condition_key = system.condition_key(variable_name)
                candidate_actions = self._candidate_actions(variable_name)
                action_name, action_source = self._choose_action(
                    system, condition_key, candidate_actions
                )

                before_value = system.variable[variable_name]
                before_distance = self._distance_from_bounds(system, variable_name)
                self.regulation.apply_action(action_name, system)
                after_value = system.variable[variable_name]
                after_distance = self._distance_from_bounds(system, variable_name)

                improved = after_distance < before_distance
                solved = system.variable_status(variable_name) == "in_bounds"

                self._update_memory(
                    system,
                    condition_key,
                    action_name,
                    candidate_actions,
                    improved,
                    solved,
                )

                learning_event = {
                    "variable": variable_name,
                    "condition": condition_key,
                    "action": action_name,
                    "source": action_source,
                    "before": before_value,
                    "after": after_value,
                    "improved": improved,
                    "solved": solved,
                }
                learning_steps.append(learning_event)
                system.record_learning(learning_event)

                attempts += 1

        return learning_steps
