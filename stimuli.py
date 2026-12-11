def get_sample_stimuli(cycle: int, high_noise: bool = True, shifted_priority: bool = False) -> list[dict]:
    """Genera un lote de estímulos para cada ciclo de simulación."""
    if shifted_priority and cycle >= 25:
        critical_type = "optimizacion_critica"
        suggested = ["priorizar_optimizacion", "registrar_evento"]
    else:
        critical_type = "alerta_operativa"
        suggested = ["atender_alerta", "escalar_soporte"]

    stimuli = [
        {
            "id": f"ev_{cycle}_1",
            "tipo": critical_type,
            "saliencia": 0.85 if cycle % 2 == 0 else 0.72,
            "urgencia": 0.80,
            "relevancia": 0.75,
            "acciones_sugeridas": suggested,
        }
    ]

    distractor_count = 4 if high_noise else 1
    for idx in range(distractor_count):
        stimuli.append(
            {
                "id": f"ruido_{cycle}_{idx}",
                "tipo": "notificacion_rutinaria",
                "saliencia": 0.20,
                "urgencia": 0.15,
                "relevancia": 0.25,
                "acciones_sugeridas": ["ignorar_o_archivar"],
            }
        )

    return stimuli