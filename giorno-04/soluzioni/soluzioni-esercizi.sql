-- 1
SELECT nome, cognome FROM clienti WHERE citta = 'Torino' ORDER BY cognome;
-- 2
SELECT id, data, totale FROM ordini WHERE totale > 100 ORDER BY totale DESC;
-- 3
SELECT COUNT(*) FROM clienti WHERE email IS NULL;
-- 4
SELECT nome, cognome FROM clienti WHERE citta = 'Milano' AND iscritto_il BETWEEN '2026-01-01' AND '2026-12-31';
-- 5
SELECT o.data, o.totale, c.nome, c.cognome
FROM ordini o JOIN clienti c ON c.id = o.cliente_id
WHERE o.stato = 'nuovo';
-- 6
SELECT stato, COUNT(*) FROM ordini GROUP BY stato ORDER BY COUNT(*) DESC;
-- 7
SELECT c.citta, SUM(o.totale) AS speso
FROM ordini o JOIN clienti c ON c.id = o.cliente_id
WHERE o.stato <> 'annullato'
GROUP BY c.citta ORDER BY speso DESC;
-- 8
SELECT c.nome, c.cognome, COUNT(*) AS ordini
FROM ordini o JOIN clienti c ON c.id = o.cliente_id
WHERE o.stato <> 'annullato'
GROUP BY c.id, c.nome, c.cognome
HAVING COUNT(*) >= 2;
-- 9
SELECT c.nome, c.cognome, o.totale
FROM ordini o JOIN clienti c ON c.id = o.cliente_id
ORDER BY o.totale DESC LIMIT 1;
-- 10 (con NOT IN, oppure NOT EXISTS)
SELECT nome, cognome FROM clienti WHERE id NOT IN (SELECT cliente_id FROM ordini);
