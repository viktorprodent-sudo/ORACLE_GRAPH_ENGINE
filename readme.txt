# ORACLE GRAPH ENGINE V2

## Présentation

ORACLE GRAPH ENGINE V2 est le moteur de génération du graphe du jeu de société **ORACLE**.

Son objectif est de produire automatiquement une architecture de jeu cohérente à partir d'une base de données de cartes, tout en respectant les contraintes mathématiques définies par les règles du jeu.

Le moteur ne contient aucun contenu narratif.
Il ne gère que la structure du jeu.

---

# Objectifs

Le moteur doit pouvoir :

- lire les cartes depuis un fichier Excel
- construire automatiquement un graphe valide
- équilibrer les connexions
- minimiser les croisements
- calculer les routes
- générer un plateau SVG
- garantir le respect des contraintes

---

# Contraintes du jeu

## Structure

- 10 tours
- 12 destins
- 3 cartes de départ
- aucune connexion ne saute un tour

## Sorties

Chaque carte possède :

- minimum 2 sorties
- maximum 3 sorties

Exception :

- cartes du dernier tour → Destins

## Entrées

Tour 1

- aucune entrée

Tour 2

- minimum 1 entrée
- maximum 3 entrées

Tours 3 à 10

- minimum 2 entrées
- maximum 5 entrées

## Routes

Les routes sont calculées automatiquement.

Elles ne sont plus enregistrées dans l'Excel.

Le moteur privilégie :

1. même route
2. route voisine
3. changement important uniquement si nécessaire

---

# Architecture

```
ORACLE_GRAPH_ENGINE_V2

archives/
output/
data/
docs/
tests/
src/

README.md
```

---

# Modules

## model.py

Définition des objets.

- Card
- Transition
- Graph

---

## reader.py

Lecture du fichier Excel.

---

## allocator.py

Détermine le nombre d'entrées et de sorties de chaque carte.

Aucun lien n'est créé.

---

## matcher.py

Construit toutes les connexions.

---

## validator.py

Vérifie :

- entrées
- sorties
- routes
- destins
- cohérence globale

---

## repair.py

Corrige automatiquement les incohérences détectées.

---

## optimizer.py

Améliore le graphe.

Objectifs :

- réduire les croisements
- conserver les routes
- améliorer la lisibilité

---

## layout.py

Calcule les positions des cartes.

---

## svg.py

Dessine le plateau final.

---

## engine.py

Point d'entrée du moteur.

Pipeline :

Reader
↓

Allocator
↓

Matcher
↓

Validator

↓

Repair

↓

Validator

↓

Optimizer

↓

Validator

↓

Layout

↓

SVG

---

# Développement

Tous les modules suivent le même cycle :

1. Spécification
2. Développement
3. Tests
4. Validation
5. Freeze

Un module validé n'est plus modifié sauf correction de bug.

---

# Philosophie

Le moteur est entièrement déterministe.

À partir d'un même fichier Excel, il doit toujours produire exactement le même graphe.

Toutes les décisions doivent être explicables.

Aucune connexion n'est créée au hasard.

---

# Version

ORACLE GRAPH ENGINE V2

Début du développement : juillet 2026
Statut : Architecture