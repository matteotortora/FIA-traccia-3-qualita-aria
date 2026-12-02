# Traccia 3 - Monitoraggio della qualità dell’aria

Scrivere un programma Python per l'analisi dei dati di monitoraggio ambientale.

Il file di input è un CSV contenente misurazioni giornaliere relative a diverse stazioni di monitoraggio ambientale. I dati sono sintetici.

Ciascuna riga contiene le seguenti informazioni:

| Campo | Descrizione |
|---|---|
| `date` | Data (`YYYY-MM-DD`) |
| `station` | Identificativo della stazione |
| `temperature` | Temperatura (°C), una cifra decimale |
| `humidity` | Umidità relativa (%), intero |
| `pm10` | Concentrazione di PM10 (µg/m³), intero |
| `rainfall` | Precipitazioni giornaliere (mm), una cifra decimale |

Per ogni coppia stazione-data è presente una sola misurazione. Non vi sono dati mancanti. Nella cartella `data` sono disponibili tre file di test, con rispettivamente 15, 300 e 36.500 misurazioni (intestazione esclusa).

## Elaborazioni richieste

Utilizzare una soglia di riferimento pari a 50 µg/m³ per il PM10 (valore convenzionale ai fini dell'esercitazione).

Per ciascuna stazione calcolare:

1. La concentrazione media di PM10.
2. Il numero di misurazioni strettamente superiori alla soglia.
3. Il superamento medio della soglia, ossia la media delle differenze tra concentrazione e soglia, considerando esclusivamente le misurazioni superiori alla soglia. Se non vi sono superamenti, riportare 0.

Individuare inoltre la stazione con il maggior numero di superamenti.

## Interfaccia utente

Il programma deve:

- Richiedere il percorso del file di input e leggere i dati.
- Consentire di specificare una data iniziale e una data finale (formato `YYYY-MM-DD`). Entrambi gli estremi sono inclusi. Se una data non viene specificata, non applicare il relativo limite; se entrambe sono omesse, analizzare tutti i dati.
- Visualizzare a terminale le statistiche e il risultato globale richiesto dalla traccia.
- Richiedere il percorso del file di output e salvare le statistiche in formato CSV, con intestazione e una riga per stazione. Il risultato globale deve essere visualizzato a terminale e non va inserito nel CSV.

Se non vi sono misurazioni nell'intervallo selezionato, segnalarlo e terminare senza errori, senza scrivere il file di output. Si assumano input validi (compresi i percorsi e le date specificate). In caso di parità tra stazioni, scegliere quella con identificativo alfabeticamente precedente. Riportare i valori decimali con due cifre decimali in output; non arrotondare le statistiche intermedie. I risultati possono essere riportati in qualsiasi ordine.

## Linee guida per lo svolgimento

- Uno studente sviluppa l'interfaccia utente (`main.py`), inclusa la lettura, la selezione dei dati e la scrittura dei risultati. L'altro sviluppa le funzioni di elaborazione (`analysis.py`). Quest'ultimo modulo non deve interagire con l'utente né leggere o scrivere file.
- Prima di iniziare, concordare le funzioni, i parametri, le strutture dati e i valori restituiti. Riportare brevemente l'interfaccia concordata nel README del fork (un solo studente si occupi della modifica).
- Utilizzare esclusivamente Python e la sua libreria standard. Non è consentito utilizzare NumPy, Pandas, Matplotlib o altre librerie esterne.
- Effettuare un fork per coppia, aggiungere il secondo studente come collaboratore e clonare il fork su entrambi i computer. Sviluppare su due branch distinti, `interface` e `computation`, effettuando commit e push progressivi da parte di entrambi.
- Verificare separatamente le due componenti, anche con semplici dati di prova. Integrare i branch in `main`, verificare il programma completo e fare il push di `main`.
- Al termine delle due ore, aprire una pull request dal `main` del fork verso il `main` del repository del docente. Non effettuare il merge della pull request. Non modificare il branch consegnato dopo la scadenza.

È preferibile consegnare un programma eseguibile che implementa solo parte delle funzionalità richieste, piuttosto che un programma completo ma non funzionante.

## Esempio di risultato

Analizzando l’intero file `data/test_small.csv`, il file di output deve contenere le seguenti informazioni (l’ordine delle righe non è vincolante):

```csv
station,mean_pm10,n_exceedances,mean_excess
S01,50.00,2,6.00
S02,58.00,3,15.00
S03,40.00,0,0.00
```

Risultato globale a terminale: **Stazione con maggior numero di superamenti: S02**.

## Estensione facoltativa

Consentire all’utente di specificare la soglia di riferimento.

## Interfaccia concordata

Il progetto è suddiviso in due moduli:

- `main.py` (branch `interface`): lettura del CSV, acquisizione degli input, filtraggio temporale, visualizzazione e salvataggio dei risultati.
- `analysis.py` (branch `computation`): elaborazione statistica dei dati, senza interazione con l'utente né lettura o scrittura di file.

I dati sono rappresentati mediante una lista di dizionari contenenti almeno le chiavi `date` (stringa YYYY-MM-DD), `station` (stringa) e `pm10` (intero).

Il modulo `analysis.py` espone le seguenti funzioni:

- `calculate_statistics(data, threshold=50)`: restituisce una lista di dizionari contenenti le chiavi `station`, `mean_pm10`, `n_exceedances` e `mean_excess`.
- `station_with_most_exceedances(statistics)`: restituisce l'identificativo della stazione con il maggior numero di superamenti. In caso di parità viene selezionata la stazione alfabeticamente precedente.

Le statistiche vengono calcolate senza arrotondamenti intermedi. La formattazione a due cifre decimali viene applicata esclusivamente durante la stampa e il salvataggio dei risultati.

Entrambi i moduli utilizzano esclusivamente la libreria standard di Python.