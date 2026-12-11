class BioCognitiveAgent:
    """Emulación funcional de atención selectiva, memoria de trabajo y decisión adaptativa."""

    def __init__(self, capacity: int = 5, decay: float = 0.85, learning_rate: float = 0.2):
        self.capacity = capacity
        self.decay = decay
        self.learning_rate = learning_rate
        self.working_memory: list[dict] = []
        self.knowledge_base: dict[tuple[str, str], float] = {}

    def attend(self, stimuli: list[dict], threshold: float = 0.45) -> list[dict]:
        selected = []
        for s in stimuli:
            score = (
                0.4 * s["saliencia"]
                + 0.4 * s["urgencia"]
                + 0.2 * s.get("relevancia", 0.5)
            )
            if score >= threshold:
                item = dict(s)
                item["activation"] = round(score, 4)
                selected.append(item)
        return sorted(selected, key=lambda x: x["activation"], reverse=True)

    def update_working_memory(self, attended_items: list[dict]) -> None:
        updated = []
        for item in self.working_memory:
            decayed_item = dict(item)
            decayed_item["activation"] = round(decayed_item["activation"] * self.decay, 4)
            if decayed_item["activation"] >= 0.15:
                updated.append(decayed_item)

        for new_item in attended_items:
            updated.append(dict(new_item))

        updated.sort(key=lambda x: x["activation"], reverse=True)
        self.working_memory = updated[: self.capacity]

    def decide(self, options: list[str]) -> tuple[str, tuple[str, str]]:
        context_tag = self.working_memory[0]["tipo"] if self.working_memory else "neutro"
        best_option = options[0]
        best_score = float("-inf")

        for opt in options:
            key = (context_tag, opt)
            learned_val = self.knowledge_base.get(key, 0.0)
            suggested = self.working_memory[0].get("acciones_sugeridas", []) if self.working_memory else []
            context_bonus = 0.3 if opt in suggested else 0.0
            total_score = learned_val + context_bonus
            if total_score > best_score:
                best_score = total_score
                best_option = opt

        return best_option, (context_tag, best_option)

    def learn(self, state_action: tuple[str, str], reward: float) -> None:
        current = self.knowledge_base.get(state_action, 0.0)
        self.knowledge_base[state_action] = round(
            current + self.learning_rate * (reward - current), 4
        )