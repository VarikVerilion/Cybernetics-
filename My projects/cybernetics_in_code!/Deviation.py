class Deviation:
    def __init__(self):
        self.previous_state = None
        self.current_state = None
        self.last_deviation = {}

    def _copy_state(self, state):
        return {
            "energy": state["energy"],
            "temperature": state["temperature"],
            "stress": state["stress"],
            "stability": state["stability"],
        }

    def observe(self, state):
        next_state = self._copy_state(state)

        if self.current_state is None:
            self.current_state = next_state
            self.last_deviation = {}
            return self.last_deviation

        self.previous_state = self.current_state
        self.current_state = next_state
        self.last_deviation = self.calculate_deviation(
            self.previous_state, self.current_state
        )
        return self.last_deviation

    def calculate_deviation(self, previous_state, current_state):
        deviation_report = {}

        for variable_name in current_state:
            previous_value = previous_state[variable_name]
            current_value = current_state[variable_name]
            change = current_value - previous_value

            if change != 0:
                deviation_report[variable_name] = {
                    "previous": previous_value,
                    "current": current_value,
                }

        return deviation_report

    def get_last_deviation(self):
        return self.last_deviation

    def changed_variables(self):
        return self.last_deviation

    def format_changes(self):
        return [
            f"{variable_name}: {details['previous']} -> {details['current']}"
            for variable_name, details in self.last_deviation.items()
        ]

