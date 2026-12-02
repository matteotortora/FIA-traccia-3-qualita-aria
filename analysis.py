def concentrazione_media(misurazioni: list[dict]) -> list[dict]:
    dati_per_stazioni = {}
    for misurazione in misurazioni:
        stazione = misurazione["station"]
        pm10 = float(misurazione["pm10"])

        dati_per_stazioni[stazione][0] += pm10
        dati_per_stazioni[stazione][1] += 1

    risultati = []
    for stazione, valori in dati_per_stazioni.items():
        media = valori[0] / valori[1]
        risultati.append({
            "station": stazione,
            "mean_pm10": media
        })

    return risultati

def misurazioni_superiori_e_superamento_medio(
    misurazioni: list[dict], soglia: float = 50.0
) -> tuple[int, float]:
    
    numero_mis_superiori = 0
    somma_superamenti = 0.0

    for misurazione in misurazioni:
        pm10 = float(misurazione["pm10"])
        if pm10 > soglia:
            numero_mis_superiori += 1
            somma_superamenti += pm10 - soglia

    if numero_mis_superiori == 0:
        sup_medio = 0.0
    else:
        sup_medio = somma_superamenti / numero_mis_superiori

    return numero_mis_superiori, sup_medio

def stazione_maggior_superamenti(statistiche_stazioni: list[dict]) -> str | None:

    stazione_top = None
    max_superamenti = -1

    for stat in statistiche_stazioni:
        stazione = stat["station"]
        superamenti = stat["n_exceedances"]

        if superamenti > max_superamenti:
            max_superamenti = superamenti
            stazione_top = stazione
        elif superamenti == max_superamenti and (stazione_top is None or stazione < stazione_top):
            stazione_top = stazione

    return stazione_top