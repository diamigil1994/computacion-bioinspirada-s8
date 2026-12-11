from cognitive_engine import BioCognitiveAgent
from stimuli import get_sample_stimuli


def run_scenario(name: str, cycles: int = 50, capacity: int = 5, shifted_priority: bool = False) -> dict:
    agent = BioCognitiveAgent(capacity=capacity, decay=0.85, learning_rate=0.2)
    options = ["atender_alerta", "escalar_soporte", "priorizar_optimizacion", "registrar_evento", "ignorar_o_archivar"]
    correct_decisions = 0

    for cycle in range(1, cycles + 1):
        stimuli = get_sample_stimuli(cycle=cycle, high_noise=True, shifted_priority=shifted_priority)
        attended = agent.attend(stimuli)
        agent.update_working_memory(attended)
        chosen, state_action = agent.decide(options)

        expected_type = "optimizacion_critica" if (shifted_priority and cycle >= 25) else "alerta_operativa"
        expected_actions = ["priorizar_optimizacion", "registrar_evento"] if expected_type == "optimizacion_critica" else ["atender_alerta", "escalar_soporte"]

        reward = 1.0 if chosen in expected_actions else -0.5
        if reward > 0:
            correct_decisions += 1

        agent.learn(state_action, reward)

    accuracy = round((correct_decisions / cycles) * 100, 2)
    return {
        "escenario": name,
        "capacidad_wm": capacity,
        "aciertos_pct": accuracy,
        "tamano_wm_final": len(agent.working_memory),
        "reglas_aprendidas": len(agent.knowledge_base),
    }


if __name__ == "__main__":
    results = [
        run_scenario("Ruido alto estable (K=5)", capacity=5, shifted_priority=False),
        run_scenario("Cambio de prioridad en ciclo 25 (K=5)", capacity=5, shifted_priority=True),
        run_scenario("Ruido alto estable (K=3)", capacity=3, shifted_priority=False),
    ]
    for r in results:
        print(r)