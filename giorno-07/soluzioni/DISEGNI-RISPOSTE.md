# Prevedi il disegno · le risposte

Da leggere insieme dopo ogni scheda, guardando il disegno di Python Tutor.

### Scheda 1 · Due veicoli, due scatole

Due scatole, due etichette. Ogni scatola ha i suoi tre dati: `targa`, `marca`, `km` (che parte da 0). Stampa `Fiat Piaggio`.

### Scheda 2 · Due etichette, una scatola

Una scatola sola, con **due etichette**: è la stessa macchina, chiamata in due modi. Il viaggio fatto con `auto_di_mamma` lo vede anche `panda`. Stampa `300`.

### Scheda 3 · Dove punta self?

`self` è **l'oggetto prima del punto**: nella prima chiamata è la scatola di `panda`, nella seconda quella di `vespa`. Su Python Tutor guardate il riquadro di `viaggia`: la freccia di `self` cambia scatola. Stampa `120 40`.

### Scheda 4 · Il self dimenticato

Dentro la scatola c'è solo `marca`. `targa = targa` scrive su un foglietto che sta **dentro `__init__`** e che viene buttato via appena `__init__` finisce: senza `self.` il dato non entra nella scatola. La prima `print` stampa `Fiat`, la seconda dà `AttributeError: 'Veicolo' object has no attribute 'targa'`.

### Scheda 5 · Il figlio eredita

Python cerca il metodo prima in `Automobile`, poi, se non lo trova, nel genitore `Veicolo`. La scatola ha quattro dati: `targa`, `marca` e `km` li scrive l'`__init__` di `Veicolo` (chiamato da `super()`), `porte` lo aggiunge `Automobile`. Senza `super().__init__`, la scatola avrebbe solo `porte`. Stampa `5 50`, poi `Fiat AB123CD, 50 km`.

### Scheda 6 · Il figlio cambia idea

`Moto` usa l'`__init__` di `Veicolo`, ereditato. `descrivi` invece è riscritto in `Moto`, e vince: Python lo trova prima lì. Stampa `Fiat AB123CD, 0 km`, poi `Moto Piaggio, 0 km`.

### Scheda 7 · Un garage di oggetti

`garage[2]` è la scatola della moto, `.viaggia(30)` la chiama con `self` attaccato lì. Nel `for`, ogni oggetto usa il **suo** `descrivi`: quello di `Veicolo` per l'auto, quello di `Moto` per la moto. Stampa `Fiat AB123CD, 0 km`, poi `Moto Piaggio, 30 km`.
