-- PASSO 1 · Il verbale del 13 ottobre sulla Linea Menta
SELECT data, ora, luogo, tipo, descrizione
FROM verbali
WHERE data = '2026-10-13' AND descrizione LIKE '%Menta%';

-- PASSO 2a · Il sassofonista che suona a Porta Codice
SELECT p.id, p.nome, p.cognome, l.strumento
FROM licenze_artisti l
JOIN persone p ON p.id = l.persona_id
WHERE l.stazione = 'Porta Codice' AND l.strumento = 'sassofono';

-- PASSO 2b · La signora dell'ultimo civico di Via dei Tornelli
SELECT id, nome, cognome, civico
FROM persone
WHERE via = 'Via dei Tornelli'
ORDER BY civico DESC
LIMIT 1;

-- PASSO 3 · Cosa hanno visto
SELECT p.nome, p.cognome, t.testo
FROM testimonianze t
JOIN persone p ON p.id = t.persona_id
WHERE (p.nome = 'Fernando' AND p.cognome = 'Pozzi')
   OR (p.nome = 'Adalgisa' AND p.cognome = 'Brivio');

-- PASSO 4 · Abbonamento annuale MN-77…, entrato a Porta Codice prima delle 23:52
SELECT p.nome, p.cognome, p.professione, a.codice, t.ora
FROM tornelli t
JOIN abbonamenti a ON a.codice = t.abbonamento
JOIN persone p ON p.id = a.persona_id
WHERE t.stazione = 'Porta Codice'
  AND t.data = '2026-10-13'
  AND t.ora BETWEEN '23:40' AND '23:52'
  AND t.verso = 'entrata'
  AND a.codice LIKE 'MN-77%'
  AND a.tipo = 'annuale';

-- PASSO 5 · Chi è sceso dal treno? (uno dei due esce a Piazza Query)
SELECT p.nome, p.cognome, t.stazione, t.data, t.ora, t.verso
FROM tornelli t
JOIN abbonamenti a ON a.codice = t.abbonamento
JOIN persone p ON p.id = a.persona_id
WHERE a.codice IN ('MN-7719', 'MN-7731')
ORDER BY t.data, t.ora;

-- PASSO 6 · Il badge della porta di servizio di Vecchia Fiera all'1:12
SELECT ab.badge, ab.ora, d.matricola, d.squadra, p.nome, p.cognome
FROM accessi_badge ab
JOIN dipendenti d ON d.badge = ab.badge
JOIN persone p ON p.id = d.persona_id
WHERE ab.stazione = 'Vecchia Fiera' AND ab.data = '2026-10-14' AND ab.ora BETWEEN '01:00' AND '01:30';

-- PASSO 7 · Il titolare del badge era in ferie: depistaggio
SELECT f.*, p.nome, p.cognome
FROM ferie f
JOIN dipendenti d ON d.matricola = f.matricola
JOIN persone p ON p.id = d.persona_id
WHERE d.badge = 'B-0451';

-- PASSO 8 · Chi della sua squadra aveva l'abbonamento MN-77 annuale?
SELECT p.nome, p.cognome, d.squadra, a.codice, a.tipo
FROM dipendenti d
JOIN persone p ON p.id = d.persona_id
JOIN abbonamenti a ON a.persona_id = p.id
WHERE d.squadra = 'Notte 3';

SELECT verifica('Furio Ganassi');

-- EXTRA 2 · Chi gli ha fatto tre bonifici?
SELECT p.nome, p.cognome, p.professione, COUNT(*) AS quanti, SUM(b.importo) AS totale
FROM bonifici b
JOIN persone p ON p.id = b.da_persona
WHERE b.a_persona = (SELECT id FROM persone WHERE nome = 'Furio' AND cognome = 'Ganassi')
GROUP BY p.nome, p.cognome, p.professione
HAVING COUNT(*) = 3;

-- EXTRA 3 · Chi lo chiamava da un fisso, dopo le 22, per meno di un minuto?
SELECT p.nome, p.cognome, COUNT(*) AS telefonate, MAX(c.durata_sec) AS durata_max
FROM telefonate c
JOIN telefoni f ON f.numero = c.chiamante
JOIN persone p ON p.id = f.persona_id
WHERE c.ricevente = (SELECT t.numero FROM telefoni t JOIN persone x ON x.id = t.persona_id
                     WHERE x.nome = 'Furio' AND x.cognome = 'Ganassi')
  AND f.tipo = 'fisso'
  AND c.ora >= '22:00'
GROUP BY p.nome, p.cognome
ORDER BY durata_max;

SELECT verifica_mandante('Ercole Ravanelli');
