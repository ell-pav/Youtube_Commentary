# YouTube AI Comment Generator

Application d'intelligence artificielle permettant d'analyser une vidéo YouTube, d'en extraire le contenu principal puis de générer automatiquement un commentaire cohérent en fonction d'un sentiment souhaité.

Le projet combine plusieurs approches modernes de l'IA :

- Machine Learning supervisé
- NLP (Natural Language Processing)
- Large Language Models (LLM)
- Retrieval-Augmented Generation (RAG)
- MLOps
- Développement Full Stack

---

# Objectifs du projet

L'objectif est de construire un système capable de :

1. Récupérer la transcription d'une vidéo YouTube
2. Résumer automatiquement son contenu
3. Générer un commentaire réaliste
4. Contrôler le sentiment du commentaire (positif ou négatif)
5. Vérifier automatiquement la cohérence du résultat
6. Utiliser une mémoire vectorielle pour améliorer la génération

---

# Fonctionnalités

## Analyse de vidéos YouTube

- Extraction automatique des sous-titres
- Nettoyage du texte
- Découpage et indexation du contenu

## Résumé automatique

Utilisation du modèle :

- Phi-3 (Ollama)

afin de produire un résumé concis du contenu de la vidéo.

## Génération de commentaires

Le système génère automatiquement un commentaire :

- naturel
- court
- réaliste
- adapté au sentiment demandé

## Validation automatique

Chaque commentaire généré est analysé par :

- DistilBERT

Si le sentiment détecté ne correspond pas au sentiment demandé, le système regénère automatiquement un nouveau commentaire.

Cette logique correspond à une boucle agentique simple de type :

```text
Generate
   ↓
Validate
   ↓
Retry