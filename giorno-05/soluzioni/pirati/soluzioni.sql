-- 1
SELECT nome, capitano FROM navi WHERE bandiera = 'pirata' ORDER BY nome;
-- 2
SELECT porto, data, bottino FROM arrembaggi WHERE bottino > 5000 ORDER BY bottino DESC;
-- 3
SELECT COUNT(*) FROM navi WHERE porto_base IS NULL;
-- 4
SELECT nome, cannoni FROM navi WHERE bandiera = 'Marina' AND cannoni > 30;
-- 5
SELECT a.porto, a.data, n.nome, n.capitano
FROM arrembaggi a JOIN navi n ON n.id = a.nave_id
WHERE a.esito = 'fallito';
-- 6
SELECT esito, COUNT(*) FROM arrembaggi GROUP BY esito;
-- 7
SELECT n.nome, SUM(a.bottino) AS totale
FROM arrembaggi a JOIN navi n ON n.id = a.nave_id
WHERE a.esito = 'riuscito'
GROUP BY n.nome
ORDER BY totale DESC;
-- 8
SELECT n.nome, n.capitano, COUNT(*) AS riusciti
FROM arrembaggi a JOIN navi n ON n.id = a.nave_id
WHERE a.esito = 'riuscito'
GROUP BY n.id, n.nome, n.capitano
HAVING COUNT(*) >= 2;
-- 9
SELECT n.nome, n.capitano, a.bottino
FROM arrembaggi a JOIN navi n ON n.id = a.nave_id
ORDER BY a.bottino DESC
LIMIT 1;
-- 10 (con NOT IN, oppure NOT EXISTS)
SELECT nome, capitano FROM navi WHERE id NOT IN (SELECT nave_id FROM arrembaggi);
