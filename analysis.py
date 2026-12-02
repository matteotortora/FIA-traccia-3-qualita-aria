

# ==========================================================
# FUNZIONE 1: CALCOLO DELLE STATISTICHE PER OGNI STAZIONE
# ==========================================================

# La funzione riceve:
# - data: lista di dizionari contenenti le misurazioni
#   già filtrate per data dallo studente A.
# - threshold: soglia di riferimento del PM10, pari
#   di default a 50, come richiesto dalla traccia.

def calculate_statistics(data, threshold=50):

    # ------------------------------------------------------
    # STEP 1: RAGGRUPPAMENTO DELLE MISURAZIONI PER STAZIONE
    # ------------------------------------------------------

    # Vogliamo separare le misurazioni delle diverse stazioni
    # per poter calcolare le statistiche di ciascuna.
    
    # Creiamo un dizionario inizialmente vuoto.
    # Le chiavi saranno gli identificativi delle stazioni,
    # mentre i valori saranno le liste delle misure di PM10.

    stations = {}

    # Scorriamo tutte le righe del dataset ricevuto.

    for row in data:

        # Estraiamo l'identificativo della stazione
        # e la relativa concentrazione di PM10.

        station = row["station"]
        pm10 = row["pm10"]

        # Se la stazione non è ancora presente nel dizionario,
        # la aggiungiamo associandole una lista vuota.

        if station not in stations:
            stations[station] = []

        # Aggiungiamo la misurazione di PM10 alla lista
        # associata alla stazione corrente.

        stations[station].append(pm10)

    # Al termine del ciclo avremo, ad esempio:
    #
    # stations = {
    #     "S01": [40, 50, 60],
    #     "S02": [70, 45, 80],
    #     "S03": [30, 40, 50]
    # }
    #
    # Adesso possiamo elaborare separatamente ogni stazione.


    # ------------------------------------------------------
    # STEP 2: CALCOLO DELLE STATISTICHE
    # ------------------------------------------------------

    # Creiamo una lista vuota nella quale salveremo
    # i risultati delle elaborazioni di ogni stazione.

    statistics = []

    # Il metodo .items() permette di scorrere il dizionario
    # ottenendo contemporaneamente:
    # - station: identificativo della stazione;
    # - values: lista delle sue misurazioni di PM10.

    for station, values in stations.items():

        # --------------------------------------------------
        # STEP 2.1: CALCOLO DELLA CONCENTRAZIONE MEDIA
        # --------------------------------------------------

        # Sommiamo tutte le misurazioni della stazione
        # e dividiamo per il numero totale di misurazioni.
        #
        # sum(values) = somma delle misurazioni
        # len(values) = numero delle misurazioni

        mean_pm10 = sum(values) / len(values)


        # --------------------------------------------------
        # STEP 2.2: INDIVIDUAZIONE DEI SUPERAMENTI
        # --------------------------------------------------

        # Creiamo una lista nella quale inseriremo
        # le differenze tra le misurazioni sopra soglia
        # e la soglia stessa.

        exceedances = []

        # Scorriamo tutte le misurazioni della stazione.

        for value in values:

            # Verifichiamo se la misurazione è strettamente
            # superiore alla soglia.
            #
            # Utilizziamo > e non >= perché un valore
            # esattamente pari a 50 non è un superamento.

            if value > threshold:

                # Calcoliamo di quanto la misurazione
                # supera la soglia e salviamo la differenza.
                #
                # Esempio:
                # PM10 = 65, soglia = 50
                # Superamento = 65 - 50 = 15

                exceedances.append(value - threshold)


        # --------------------------------------------------
        # STEP 2.3: NUMERO DI SUPERAMENTI
        # --------------------------------------------------

        # La lunghezza della lista exceedances rappresenta
        # il numero di misurazioni che superano la soglia.

        n_exceedances = len(exceedances)


        # --------------------------------------------------
        # STEP 2.4: SUPERAMENTO MEDIO DELLA SOGLIA
        # --------------------------------------------------

        # Se esiste almeno un superamento, calcoliamo
        # la media delle differenze precedentemente salvate.

        if n_exceedances > 0:

            mean_excess = sum(exceedances) / n_exceedances

        # Se nessuna misurazione supera la soglia,
        # assegniamo direttamente il valore 0.0.
        #
        # In questo modo rispettiamo la traccia ed evitiamo
        # una divisione per zero.

        else:

            mean_excess = 0.0


        # --------------------------------------------------
        # STEP 2.5: SALVATAGGIO DEI RISULTATI DELLA STAZIONE
        # --------------------------------------------------

        # Una volta calcolate tutte le statistiche,
        # le inseriamo in un dizionario.
        #
        # Aggiungiamo poi il dizionario alla lista statistics.
        #
        # I nomi delle chiavi rispettano esattamente
        # le convenzioni stabilite con lo studente A.

        statistics.append({
            "station": station,
            "mean_pm10": mean_pm10,
            "n_exceedances": n_exceedances,
            "mean_excess": mean_excess
        })

    # ------------------------------------------------------
    # STEP 3: RESTITUZIONE DEI RISULTATI
    # ------------------------------------------------------

    # Restituiamo la lista contenente le statistiche
    # di tutte le stazioni.
    #
    # Non arrotondiamo i risultati a due cifre decimali:
    # la formattazione sarà effettuata dallo studente A
    # durante la visualizzazione e il salvataggio del CSV.

    return statistics


# ==========================================================
# FUNZIONE 2: STAZIONE CON IL MAGGIOR NUMERO DI SUPERAMENTI
# ==========================================================

# Questa funzione riceve la lista statistics,
# precedentemente restituita dalla prima funzione.
#
# L'obiettivo è confrontare il numero di superamenti
# delle diverse stazioni e individuare quella con più
# superamenti della soglia.

def station_with_most_exceedances(statistics):

    # ------------------------------------------------------
    # STEP 1: CONTROLLO DELLA PRESENZA DI DATI
    # ------------------------------------------------------

    # Se la lista è vuota, non esistono stazioni da confrontare.
    # Restituiamo quindi None.

    if not statistics:
        return None


    # ------------------------------------------------------
    # STEP 2: INIZIALIZZAZIONE DELLE VARIABILI
    # ------------------------------------------------------

    # best_station contiene l'identificativo della stazione
    # con il maggior numero di superamenti trovato finora.

    best_station = None

    # max_exceedances contiene il massimo numero
    # di superamenti trovato finora.
    #
    # Lo inizializziamo a -1 perché il numero di superamenti
    # non può essere negativo.
    #
    # In questo modo la prima stazione verrà selezionata
    # anche se presenta zero superamenti.

    max_exceedances = -1


    # ------------------------------------------------------
    # STEP 3: CONFRONTO TRA LE STAZIONI
    # ------------------------------------------------------

    # Scorriamo la lista contenente le statistiche
    # di tutte le stazioni.

    for row in statistics:

        # Estraiamo l'identificativo della stazione
        # e il suo numero di superamenti.

        station = row["station"]
        n = row["n_exceedances"]

        # Se il numero di superamenti della stazione corrente
        # è maggiore del massimo trovato fino a questo momento,
        # aggiorniamo entrambe le variabili.

        if n > max_exceedances:

            max_exceedances = n
            best_station = station


        # --------------------------------------------------
        # STEP 4: GESTIONE DELLA PARITÀ
        # --------------------------------------------------

        # Se due stazioni hanno lo stesso numero di
        # superamenti, la traccia richiede di selezionare
        # quella alfabeticamente precedente.

        elif n == max_exceedances:

            # Python permette di confrontare direttamente
            # due stringhe attraverso l'operatore <.
            #
            # Ad esempio:
            # "S01" < "S02" restituisce True.

            if station < best_station:

                best_station = station


    # ------------------------------------------------------
    # STEP 5: RESTITUZIONE DEL RISULTATO GLOBALE
    # ------------------------------------------------------

    # Al termine del ciclo restituiamo esclusivamente
    # l'identificativo della stazione selezionata.
    #
    # Sarà lo studente A a visualizzare il risultato
    # sul terminale attraverso main.py.

    return best_station
