class System():
    def __init__(self):
        self.variable = {
                    "energy": 70,
                    "temperature": 37,
                    "stress": 20,
                    "stability": 60}
        #so it inherit the base state.

        self.bounds = {
            "energy": (69, 71),
            "temperature": (36, 38),
            "stress": (19, 21),
            "stability": (59, 61)
        }
        self.memory = {}
        self.learning_history = []

    def variable_status(self, variable_name):
        current_value = self.variable[variable_name]
        lower_bound, upper_bound = self.bounds[variable_name]

        if current_value < lower_bound:
            return "low"
        if current_value > upper_bound:
            return "high"
        return "in_bounds"

    def status_snapshot(self):
        snapshot = {}

        for name in self.variable:
            snapshot[name] = self.variable_status(name)

        return snapshot

    def condition_key(self, variable_name):
        status_signature = tuple(
            (name, self.variable_status(name))
            for name in sorted(self.variable.keys())
        )
        return (variable_name, self.variable_status(variable_name), status_signature)

    def record_learning(self, learning_event):
        self.learning_history.append(learning_event)
