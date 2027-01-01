-- Statistiques annuelles de Biblys, exécutées en lecture seule sur chaque site.
-- Remplacer 2026 par l'année du bilan et 2027 par la suivante (bornes de début incluse et de fin exclue).
-- Chaque ligne de résultat commence par un marqueur "##nom" que agregate.py sait relire.
SET SESSION TRANSACTION READ ONLY;

-- Références distinctes (EAN) en stock ou vendues dans l'année
SELECT '##ean_active', a.article_ean FROM articles a
WHERE a.article_ean > 0 AND a.article_id IN (
  SELECT article_id FROM stock
  WHERE stock_selling_date >= '2026-01-01'
     OR (stock_selling_date IS NULL AND stock_return_date IS NULL AND stock_lost_date IS NULL AND stock_purchase_date IS NOT NULL)
) GROUP BY a.article_ean;

-- Commandes payées et non annulées, par type (web / shop), avec leur montant en centimes
SELECT '##orders', IFNULL(order_type,'?'), COUNT(*), IFNULL(SUM(order_amount),0)
FROM orders WHERE order_payment_date >= '2026-01-01' AND order_payment_date < '2027-01-01' AND order_cancel_date IS NULL GROUP BY order_type;

-- Exemplaires vendus par type d'article (2 = livre numérique) et montant en centimes
SELECT '##sold_by_type', a.type_id, COUNT(*), IFNULL(SUM(s.stock_selling_price),0)
FROM stock s JOIN articles a ON a.article_id = s.article_id
WHERE s.stock_selling_date >= '2026-01-01' AND s.stock_selling_date < '2027-01-01' GROUP BY a.type_id;

-- Exemplaires vendus à 0 € (dont numériques)
SELECT '##free', COUNT(*), SUM(a.type_id = 2)
FROM stock s JOIN articles a ON a.article_id = s.article_id
WHERE s.stock_selling_date >= '2026-01-01' AND s.stock_selling_date < '2027-01-01' AND s.stock_selling_price = 0;

-- Commandes en ligne par mode de livraison (« magasin » = retrait, « aucun » = sans envoi)
SELECT '##web_shipping', IFNULL(sh.shipping_type,'aucun'), COUNT(*)
FROM orders o LEFT JOIN shipping sh ON sh.shipping_id = o.shipping_id
WHERE o.order_type = 'web' AND o.order_payment_date >= '2026-01-01' AND o.order_payment_date < '2027-01-01' AND o.order_cancel_date IS NULL
GROUP BY sh.shipping_type;

-- Pays de livraison (hors retrait en magasin)
SELECT '##countries', c.country_code, COUNT(*)
FROM orders o JOIN shipping sh ON sh.shipping_id = o.shipping_id JOIN countries c ON c.country_id = o.country_id
WHERE o.order_type = 'web' AND sh.shipping_type <> 'magasin'
  AND o.order_payment_date >= '2026-01-01' AND o.order_payment_date < '2027-01-01' AND o.order_cancel_date IS NULL
GROUP BY c.country_code;

-- Commandes et montant par jour de paiement
SELECT '##days', DATE(order_payment_date), COUNT(*), SUM(order_amount)
FROM orders WHERE order_payment_date >= '2026-01-01' AND order_payment_date < '2027-01-01' AND order_cancel_date IS NULL
GROUP BY DATE(order_payment_date);

-- Client·es en ligne distinct·es (e-mail), dont celles et ceux ayant commandé au moins deux fois
SELECT '##loyalty', COUNT(*), IFNULL(SUM(n >= 2),0), SUM(n)
FROM (SELECT LOWER(order_email) e, COUNT(*) n FROM orders
      WHERE order_type = 'web' AND order_payment_date >= '2026-01-01' AND order_payment_date < '2027-01-01' AND order_cancel_date IS NULL AND order_email <> ''
      GROUP BY e) t;

-- Évolution annuelle : exemplaires vendus par année (tous les articles), dont gratuits (prix de vente à 0 €)
SELECT '##yearly', YEAR(stock_selling_date), COUNT(*), SUM(stock_selling_price = 0)
FROM stock WHERE stock_selling_date >= '2008-01-01' AND stock_selling_date < NOW() GROUP BY YEAR(stock_selling_date);

-- Évolution annuelle par type d'article (pour retrouver le périmètre des anciens bilans)
SELECT '##yearly_types', YEAR(s.stock_selling_date), a.type_id, COUNT(*), SUM(s.stock_selling_price = 0)
FROM stock s JOIN articles a ON a.article_id = s.article_id
WHERE s.stock_selling_date >= '2011-01-01' AND s.stock_selling_date < NOW() GROUP BY YEAR(s.stock_selling_date), a.type_id;
