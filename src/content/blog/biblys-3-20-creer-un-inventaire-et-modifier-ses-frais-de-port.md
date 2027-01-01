---
title: 'Biblys 3.20 : créer un inventaire et modifier ses frais de port plus simplement'
excerpt: La nouvelle version de Biblys permet de créer un inventaire depuis l’administration et de modifier ou supprimer une option d’expédition sans se soucier des commandes passées.
published: true
draft: false
publishDate: 2027-01-01T15:30:00.000Z
author: Clément Latzarus
---

Biblys 3.20 permet de créer un inventaire depuis l’administration et simplifie la gestion des frais de port.

## Créer un inventaire

Vous pouvez désormais créer un inventaire depuis la page Inventaires, dans la partie Stock de l’administration : donnez-lui un titre, puis cliquez sur « Créer ».

Importez ensuite votre stock à la date de votre choix, et scannez vos livres un par un. Biblys compare la quantité théorique, celle de votre stock, à la quantité réelle, celle que vous avez comptée. Le bouton « Afficher les écarts » ne garde que les livres pour lesquels les deux diffèrent.

![Page d’un inventaire : pour chaque EAN, la quantité théorique, la quantité réelle et l’écart entre les deux](../../assets/images/blog/biblys-3-20-creer-un-inventaire-et-modifier-ses-frais-de-port/inventaire.png)

Seuls les exemplaires neufs sont comptés dans la quantité théorique. L’inventaire ne modifie pas votre stock : c’est à vous de corriger les écarts constatés.

## Modifier ses frais de port sans toucher aux commandes passées

Vous pouvez maintenant modifier ou supprimer une option d’expédition à tout moment, même si des commandes l’utilisent. Il n’est plus nécessaire de l’archiver d’abord : Biblys s’en charge, et les commandes passées conservent le tarif payé par vos clients.

![Liste des options d’expédition, avec un bouton pour modifier et un bouton pour supprimer chacune d’elles](../../assets/images/blog/biblys-3-20-creer-un-inventaire-et-modifier-ses-frais-de-port/options-expedition.png)

Si vous modifiez ou supprimez une option pendant qu’un client passe commande, il ne peut plus valider sa commande avec l’ancien tarif : il est renvoyé à son panier pour choisir parmi les options à jour.

## Des listes plus rapides

Les longues listes de l’administration, comme celles des éditeurs, des collections ou des ventes par article, s’affichent plus rapidement.

## Comment en profiter

Si votre site est hébergé par Biblys, la mise à jour est incluse dans votre abonnement : elle est appliquée progressivement à tous les sites, sans rien à faire de votre côté. Si vous hébergez vous-même votre site, sauvegardez votre base de données, puis passez à la version 3.20.0. Elle reprend aussi les correctifs de sécurité publiés fin décembre : ne tardez pas si vous ne les avez pas encore installés.

La liste complète des changements est disponible dans les [notes de la version 3.20.0 sur GitHub](https://github.com/biblys/biblys/releases/tag/3.20.0).

Vous avez des questions ou des suggestions ? N’hésitez pas à me contacter.
