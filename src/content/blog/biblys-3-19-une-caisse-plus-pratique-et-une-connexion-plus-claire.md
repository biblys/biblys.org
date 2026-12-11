---
title: 'Biblys 3.19 : une caisse plus pratique et une connexion plus claire'
excerpt: La nouvelle version de Biblys permet de modifier le prix d’un livre d’occasion en caisse, améliore la recherche et le panier, clarifie la page de connexion et complète l’e-mail de retrait en magasin.
published: true
draft: false
publishDate: 2026-12-11T10:54:00.000Z
author: Clément Latzarus
---

Biblys 3.19 apporte surtout des améliorations à la caisse, une page de connexion plus claire et un e-mail de retrait en magasin plus complet.

## Modifier le prix d’un livre d’occasion à la caisse

Vous pouvez désormais changer le prix d’un exemplaire d’occasion au moment de la vente, avec le bouton crayon de la ligne du panier. Le prix d’origine reste affiché, barré, et il est rétabli si vous retirez l’exemplaire du panier.

![Panier de la caisse : le prix d’un livre d’occasion a été ramené de 6 € à 4 €, l’ancien prix reste affiché barré](../../assets/images/blog/biblys-3-19-une-caisse-plus-pratique-et-une-connexion-plus-claire/caisse-prix-occasion.png)

## Une recherche et un panier revus

La recherche d’articles de la caisse affiche le titre, l’éditeur, le nombre d’exemplaires, l’état et le prix. Lorsqu’un seul article correspond, par exemple après avoir scanné un code-barres, la touche Entrée l’ajoute directement au panier. Les résultats s’affichent par-dessus la page et se ferment avec la touche Échap ou d’un clic à côté.

![Résultats de la recherche d’articles à la caisse, avec l’éditeur, le nombre d’exemplaires, l’état et le prix](../../assets/images/blog/biblys-3-19-une-caisse-plus-pratique-et-une-connexion-plus-claire/recherche-caisse.png)

Le panier a été redessiné, avec la couverture de chaque livre et un affichage adapté aux petits écrans. La caisse vous prévient aussi lorsque la communication avec le serveur échoue, et corrige une erreur d’un centime qui pouvait se produire sur certains paiements.

## Une page de connexion plus claire

La page de connexion distingue mieux le compte de votre site et le compte Axys. La connexion par e-mail est présentée en premier, et un lien explique à vos clients ce qu’est Axys.

![Page de connexion : la connexion par e-mail d’abord, puis Axys dans une section séparée](../../assets/images/blog/biblys-3-19-une-caisse-plus-pratique-et-une-connexion-plus-claire/connexion.png)

## Retrait en magasin et points relais

L’e-mail « Votre commande est disponible en magasin » reprend le commentaire du mode d’expédition : vous pouvez y indiquer votre adresse et vos horaires de retrait.

![E-mail de retrait en magasin reprenant l’adresse et les horaires d’une librairie fictive](../../assets/images/blog/biblys-3-19-une-caisse-plus-pratique-et-une-connexion-plus-claire/email-retrait.png)

La recherche d’un point relais Mondial Relay ne provoque plus d’erreur lorsqu’aucun point n’est trouvé, et la page d’une commande reste accessible lorsque le service Mondial Relay est indisponible.

## Dans l’administration

- La page d’une commande affiche le compte utilisateur qui y est lié.
- Il est de nouveau possible de lier un contributeur à un billet de blog, par exemple l’auteur d’une critique.
- Les séries en double issues d’anciens imports nooSFere sont fusionnées : tous leurs livres s’affichent de nouveau ensemble.
- La recherche et les filtres des listes de livres traitent correctement les apostrophes et les autres caractères spéciaux.
- L’annonce d’une nouvelle version n’apparaît plus pour les simples correctifs.

## Comment en profiter

Si votre site est hébergé par Biblys, la mise à jour est incluse dans votre abonnement : elle est appliquée progressivement à tous les sites, sans rien à faire de votre côté. Si vous hébergez vous-même votre site, passez à la version 3.19.0. **Sauvegardez d’abord votre base de données** : la fusion des séries ne peut pas être annulée.

La liste complète des changements est disponible dans les [notes de la version 3.19.0 sur GitHub](https://github.com/biblys/biblys/releases/tag/3.19.0).

Vous avez des questions ou des suggestions ? N’hésitez pas à me contacter.
