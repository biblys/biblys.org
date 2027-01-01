# Chiffres du bilan annuel

Chaque début d'année, l'article « Bilan N » donne les chiffres de l'année écoulée. Ce document décrit comment les
calculer à nouveau, à l'identique, pour mettre à jour le billet avant sa publication. Garder la même méthode d'une
année sur l'autre est ce qui rend les évolutions comparables.

## Ce que contient le dossier `scripts/bilan-stats/`

| Fichier        | Rôle                                                                                                       |
| -------------- | ---------------------------------------------------------------------------------------------------------- |
| `queries.sql`  | Requêtes SQL en lecture seule, exécutées sur chaque site                                                   |
| `run.py`       | Lance `queries.sql` sur chaque site en SSH et écrit `result.json` (ignoré par Git, sans donnée nominative) |
| `figures.py`   | Additionne les résultats des sites et calcule tous les chiffres (module partagé)                           |
| `aggregate.py` | Affiche les chiffres dans le terminal, pour les relire et les reporter dans le texte                       |
| `dashboard.py` | Dessine les deux images « tableau de bord » : `chiffres-cles.svg` et `annee-en-chiffres.svg`               |

Les images sont écrites dans `src/assets/images/blog/bilan-AAAA/`.

## Mettre à jour le billet avant publication

Les chiffres du billet sont arrêtés à une date provisoire. Les recalculer en janvier, une fois l'année terminée, dans
cet ordre.

### 1. Préparer

- Se placer sur la branche du billet (`content/bilan-AAAA`).
- Vérifier que l'agent SSH contient la clé (`ssh-add -l` doit en lister une). Sans elle, chaque site échoue et
  les échecs répétés d'authentification risquent de faire bloquer l'IP par l'hébergeur : ne pas relancer en boucle.
- Prévenir que des lectures vont avoir lieu sur les bases de production : elles sont en lecture seule et durent environ
  deux minutes pour seize sites.

### 2. Recalculer le chiffre d'affaires et les ventes du CLI

Vider du cache du CLI les mois qui n'étaient pas terminés lors du premier calcul, puis relancer les rapports :

```bash
sqlite3 ~/.biblys/cache.db "delete from sales where year = 2026 and month >= 9; delete from revenues where year = 2026 and month >= 9;"
biblys report:sales 2026
biblys report:revenue 2026
```

Le chiffre d'affaires du chapeau et des images vient de `report:revenue` (le cache du CLI), pas de `queries.sql`.

### 3. Lire les autres chiffres sur les sites

Remplacer les années dans `scripts/bilan-stats/queries.sql` (début inclus `2026-01-01`, fin exclue `2027-01-01`), puis, depuis le dépôt du CLI :

```bash
cd ~/Developer/biblys/cli
python3 -I ~/Developer/biblys/biblys.org/scripts/bilan-stats/run.py
python3 -I ~/Developer/biblys/biblys.org/scripts/bilan-stats/aggregate.py
```

`run.py` exclut le site de test par défaut ; pour exclure d'autres sites (satellites, sites offerts), les passer en
arguments. Une ligne `ERREUR` dans sa sortie signifie qu'un site manque : relancer une seule fois après avoir corrigé la
cause, jamais en boucle.

### 4. Régénérer les images

```bash
cd ~/Developer/biblys/biblys.org
python3 -I scripts/bilan-stats/dashboard.py 2026 src/assets/images/blog/bilan-2026
node scripts/bilan-stats/cover.mjs src/assets/images/blog/bilan-2026/chiffres-cles.svg src/assets/images/blog/bilan-2026/cover.png "Bilan 2026" "14 librairies et maisons d’édition indépendantes"
```

`cover.mjs` fabrique l'image de prévisualisation du billet (1200 × 630 en PNG, référencée par `metadata.openGraph`) à partir
des chiffres clés, avec le titre et un sous-titre à adapter chaque année (le nombre de structures est à mettre à jour) : les réseaux sociaux n'affichent pas les SVG. Ouvrir les trois fichiers pour les contrôler.

Réglages dans `dashboard.py` : marge blanche autour des tuiles (`MARGIN`, 32 px), couleurs (palette de la skill
`dataviz`, série 1 bleue et série 2 orange), textes des tuiles. Certains textes sont écrits en dur et à relire à chaque
année : « de la Belgique au Japon, du Canada à la Polynésie » (tuile des pays), « en une seule journée » et les libellés
des tuiles.

### 5. Mettre à jour le texte du billet

Les chiffres apparaissent à la main à ces endroits de `src/content/blog/bilan-AAAA.md` :

- l'extrait (`excerpt`) de l'en-tête : livres vendus et chiffre d'affaires ;
- la phrase d'ouverture : nombre de structures, livres, client·es uniques, chiffre d'affaires ;
- le texte alternatif de l'image des chiffres clés ;
- le paragraphe de progression (valeurs des deux années de comparaison et évolutions en %) ;
- le texte alternatif de l'image « en chiffres » ;
- le commentaire HTML provisoire, à supprimer à la publication, ainsi que la mention « provisoire » ;
- les listes de fonctionnalités et le nombre de versions, à vérifier dans le changelog.

- la photo de couverture (`image:` de l'en-tête, `couverture.jpg`, recadrée en 16:9) est libre de droits et créditée en bas
  du billet ; l'aperçu sur les réseaux sociaux est imposé par `metadata.openGraph.images` (`cover.png`, voir plus haut).

Puis passer `published` à `true`, fixer `publishDate`, formater (`npx prettier --write`) et vérifier le billet avec
`npm run check`.

## Définitions

| Chiffre                 | Définition                                                                                                                       | Remarque                                                                                                                                               |
| ----------------------- | -------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------ |
| Livres vendus           | Lignes de stock dont la date de vente tombe dans l'année (`stock_selling_date`)                                                  | Tous les types d'articles : papier, numérique, goodies, lots… Calcul du CLI (`report:sales`)                                                           |
| Chiffre d'affaires      | Somme des paiements exécutés dans l'année (`payments.payment_executed`)                                                          | Calcul du CLI (`report:revenue`) ; inclut les paiements de la caisse                                                                                   |
| Client·es uniques       | Adresses e-mail distinctes des commandes en ligne payées                                                                         | Comptées **par site puis additionnées** : une personne qui achète sur deux sites compte deux fois. Les ventes en caisse sont exclues, faute d'identité |
| Références au catalogue | EAN distincts des articles ayant au moins un exemplaire en stock (ni vendu, ni retourné, ni perdu) ou vendu dans l'année         | Dédoublonné entre sites. Compter toutes les fiches de la base n'aurait aucun sens : elles incluent les données bibliographiques importées              |
| Commandes               | Commandes payées dans l'année (`order_payment_date`) et non annulées                                                             | « En ligne » = `order_type = 'web'`, « en caisse » = `'shop'`                                                                                          |
| Panier moyen            | Montant des commandes (`order_amount`) divisé par leur nombre                                                                    | Hors frais de port (`order_amount` additionne les prix de vente des exemplaires)                                                                       |
| Part du numérique       | Exemplaires vendus dont l'article est de type 2 (livre numérique)                                                                | On distingue aussi les exemplaires gratuits (prix de vente à 0 €), nombreux en numérique                                                               |
| Retraits en magasin     | Commandes en ligne dont le mode de livraison est de type `magasin`, rapportées aux seules commandes en ligne avec envoi physique | Les commandes sans livraison (numérique seul) sont exclues du dénominateur                                                                             |
| Pays livrés             | Pays distincts des commandes en ligne livrées (hors retrait en magasin)                                                          | Les territoires d'outre-mer ont leur propre code pays (RE, GP, PF…)                                                                                    |
| Meilleure journée       | Jour de paiement ayant le plus de commandes, et celui ayant le plus gros montant                                                 | Calculés sur toutes les commandes, en ligne et en caisse, tous sites confondus                                                                         |
| Fidélité                | Part des client·es en ligne ayant passé au moins deux commandes dans l'année                                                     | Même réserve que pour les client·es uniques : calcul par site                                                                                          |

## Points de vigilance

- **Périmètre.** Les bilans précédents semblent exclure les sites de test, les satellites et les sites offerts. Décider
  explicitement du périmètre avant de comparer avec les années passées, et le noter ici.
- **Année en cours.** Les chiffres provisoires s'arrêtent à la date du calcul. Les recalculer en janvier, après la
  fin de l'année, et pas avant.
- **Chiffre d'affaires et caisse.** Les paiements encaissés en caisse ne sont enregistrés dans la table des paiements
  que depuis la version 3.14 (2026). Le chiffre d'affaires de 2026 n'est donc pas comparable à celui des années
  précédentes : ne pas annoncer d'évolution sans recalculer les années passées autrement.
- **Ventes à 0 €.** Elles sont exclues des livres vendus (choix de 2026), les citer séparément. L'opération Bol d'air de
  2020 pèse 43.000 exemplaires numériques à prix non nul : la courbe de la tuile des chiffres clés ne remonte donc pas avant 2021.
- **Anciens bilans.** Les chiffres publiés jusqu'en 2024 (par exemple 25.272 livres en 2024) ne sont pas reproductibles :
  recalculés avec la méthode actuelle, 2024 donne 25.914. Ne pas comparer les deux séries.
- **Données personnelles.** Les requêtes ne remontent que des agrégats, et `result.json` (ignoré par Git) ne contient
  aucune adresse e-mail. Ne pas y ajouter de colonne nominative.
- **Chiffres retirés du billet.** Le top des livres les plus vendus et un « chiffre d'impact » (part du chiffre d'affaires
  restant dans le circuit indépendant) ont été écartés en 2026 : le premier est faussé par les articles gratuits ou à
  prix symbolique, le second n'est pas calculable depuis les bases.
