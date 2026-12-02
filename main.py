import csv

try:
    from analysis import (
        concentrazione_media,
        misurazioni_superiori_e_superamento_medio,
        stazione_maggior_superamenti,
    )
except ImportError:
    # Stub provvisori per test indipendenti sul branch 'interface'
    def concentrazione_media(misurazioni: list[dict]) -> list[dict]:
        return [
            {"station": "S01", "mean_pm10": 50.0},
            {"station": "S02", "mean_pm10": 58.0},
            {"station": "S03", "mean_pm10": 40.0},
        ]

    def misurazioni_superiori_e_superamento_medio(
        misurazioni: list[dict],
        soglia: float,
    ) -> tuple[int, float]:
        valori_prova = {
            "S01": (2, 6.0),
            "S02": (3, 15.0),
            "S03": (0, 0.0),
        }
        stazione = misurazioni[0]["station"] if misurazioni else ""
        return valori_prova.get(stazione, (0, 0.0))

    def stazione_maggior_superamenti(statistiche_stazioni: list[dict]) -> str:
        return "S02"


def leggi_misurazioni(percorso_file: str) -> list[dict]:
    """Legge il file CSV e converte i campi numerici nei tipi appropriati."""
    misurazioni = []
    with open(percorso_file, mode="r", encoding="utf-8", newline="") as file:
        reader = csv.DictReader(file)
        for riga in reader:
            misurazioni.append({
                "date": riga["date"].strip(),
                "station": riga["station"].strip(),
                "temperature": float(riga["temperature"]),
                "humidity": int(riga["humidity"]),
                "pm10": int(riga["pm10"]),
                "rainfall": float(riga["rainfall"]),
            })
    return misurazioni


def filtra_per_data(
    misurazioni: list[dict],
    data_inizio: str = "",
    data_fine: str = "",
) -> list[dict]:
    """Filtra le misurazioni per intervallo di date (estremi inclusi)."""
    filtrate = []
    for m in misurazioni:
        data = m["date"]
        if data_inizio and data < data_inizio:
            continue
        if data_fine and data > data_fine:
            continue
        filtrate.append(m)
    return filtrate


def stampa_risultati(risultati: list[dict], stazione_max: str) -> None:
    """Stampa a terminale la tabella delle statistiche e il risultato globale."""
    print(f"\n{'station':<10} {'mean_pm10':>10} {'n_exceedances':>15} {'mean_excess':>12}")
    print("-" * 50)
    for r in risultati:
        print(
            f"{r['station']:<10} "
            f"{r['mean_pm10']:>10.2f} "
            f"{r['n_exceedances']:>15d} "
            f"{r['mean_excess']:>12.2f}"
        )
    print(f"\nStazione con maggior numero di superamenti: {stazione_max}")


def salva_csv(percorso_output: str, risultati: list[dict]) -> None:
    """Salva le statistiche per stazione in formato CSV con 2 cifre decimali."""
    campi = ["station", "mean_pm10", "n_exceedances", "mean_excess"]
    with open(percorso_output, mode="w", encoding="utf-8", newline="") as file:
        writer = csv.DictWriter(file, fieldnames=campi)
        writer.writeheader()
        for r in risultati:
            writer.writerow({
                "station": r["station"],
                "mean_pm10": f"{r['mean_pm10']:.2f}",
                "n_exceedances": r["n_exceedances"],
                "mean_excess": f"{r['mean_excess']:.2f}",
            })


def main() -> None:
    percorso_input = input("Percorso del file di input CSV: ").strip()
    misurazioni = leggi_misurazioni(percorso_input)

    data_inizio = input("Data iniziale (YYYY-MM-DD, Invio per omettere): ").strip()
    data_fine = input("Data finale (YYYY-MM-DD, Invio per omettere): ").strip()

    soglia_str = input("Soglia PM10 in µg/m³ (Invio per default 50): ").strip()
    soglia = float(soglia_str) if soglia_str else 50.0

    misurazioni_filtrate = filtra_per_data(misurazioni, data_inizio, data_fine)
    if not misurazioni_filtrate:
        print("Nessuna misurazione trovata nell'intervallo selezionato.")
        return

    medie_stazioni = concentrazione_media(misurazioni_filtrate)

    risultati = []
    for elemento in medie_stazioni:
        stazione = elemento["station"]
        media_pm10 = elemento["mean_pm10"]

        misurazioni_stazione = [
            m for m in misurazioni_filtrate if m["station"] == stazione
        ]
        numero_mis_superiori, sup_medio = misurazioni_superiori_e_superamento_medio(
            misurazioni_stazione,
            soglia,
        )

        risultati.append({
            "station": stazione,
            "mean_pm10": media_pm10,
            "n_exceedances": numero_mis_superiori,
            "mean_excess": sup_medio,
        })

    stazione_max = stazione_maggior_superamenti(risultati)

    stampa_risultati(risultati, stazione_max)

    percorso_output = input("\nPercorso del file di output CSV: ").strip()
    salva_csv(percorso_output, risultati)
    print(f"Risultati salvati in: {percorso_output}")


if __name__ == "__main__":
    main()