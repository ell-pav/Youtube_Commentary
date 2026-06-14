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

Cette logique correspond à une boucle agentique simple :

```text
Generate
   ↓
Validate
   ↓
Retry
```

## Mémoire vectorielle (RAG)

Le projet intègre :

- FAISS
- LlamaIndex

afin de récupérer des commentaires similaires depuis un dataset Kaggle contenant plusieurs milliers de commentaires YouTube réels.

Cette mémoire permet d'améliorer le réalisme des générations.

---

# Architecture

```text
Vidéo YouTube
        │
        ▼
Extraction Transcript
        │
        ▼
Indexation RAG
(FAISS + LlamaIndex)
        │
        ▼
Récupération du contexte
        │
        ▼
Résumé (Phi-3)
        │
        ▼
Génération commentaire
        │
        ▼
Validation sentiment
(DistilBERT)
        │
        ▼
Commentaire final
```

---

# Machine Learning

En complément du pipeline principal, un modèle supervisé a été entraîné sur le dataset de commentaires.

## Pipeline

```text
Dataset Kaggle
      │
      ▼
Train / Test Split
      │
      ▼
TF-IDF
      │
      ▼
Logistic Regression
      │
      ▼
Évaluation
```

## Résultats obtenus

### Modèle baseline

| Métrique | Score |
|-----------|---------|
| Accuracy | 88.15 % |
| Precision | 88.19 % |
| Recall | 98.91 % |
| F1-Score | 93.24 % |

### Modèle équilibré (`class_weight="balanced"`)

| Métrique | Score |
|-----------|---------|
| Accuracy | 86.73 % |
| Precision | 95.67 % |
| Recall | 87.92 % |
| F1-Score | 91.63 % |

Le second entraînement a permis d'améliorer fortement la détection des commentaires négatifs grâce à la gestion du déséquilibre des classes.

### Matrice de confusion (modèle équilibré)

```text
[[ 376   88]
 [ 267 1944]]
```

### Répartition du dataset

```text
Positive : 11 054
Negative :  2 317
```

Cette répartition montre un fort déséquilibre des classes, ce qui explique les performances initialement plus élevées sur les commentaires positifs.

---

# MLOps

Le suivi des expérimentations est réalisé avec :

- MLflow

Les métriques enregistrées incluent :

- Accuracy
- Precision
- Recall
- F1-Score

MLflow permet :

- le suivi des entraînements
- la comparaison des expérimentations
- la reproductibilité des résultats
- le monitoring des performances des modèles

---

# Technologies utilisées

## Backend

- FastAPI
- Python

## Frontend

- Streamlit

## Intelligence Artificielle

- Phi-3
- Ollama
- DistilBERT
- Transformers

## RAG

- FAISS
- LlamaIndex
- Sentence Transformers

## Machine Learning

- Scikit-Learn
- Logistic Regression
- TF-IDF

## MLOps

- MLflow

## Qualité logicielle

- Pytest
- GitHub Actions

---

# Structure du projet

```text
YoutubeComment/
│
├── backend/
│   ├── ml/
│   │   └── train_sentiment_models.py
│   │
│   ├── services/
│   │
│   └── main.py
│
├── frontend/
│   ├── views/
│   ├── auth.py
│   └── app.py
│
├── data/
│   └── YoutubeCommentsDataSet.csv
│
├── tests/
│
├── .github/
│   └── workflows/
│
├── mlruns/
│
├── requirements.txt
└── README.md
```

---

# Installation

## Cloner le dépôt

```bash
git clone https://github.com/ell-pav/Youtube_Commentary.git

cd Youtube_Commentary
```

## Créer un environnement virtuel

```bash
python -m venv .venv
```

### Windows

```bash
.venv\Scripts\activate
```

### Linux / MacOS

```bash
source .venv/bin/activate
```

## Installer les dépendances

```bash
pip install -r requirements.txt
```

---

# Configuration Ollama

Installation :

https://ollama.com

Téléchargement du modèle :

```bash
ollama pull phi3
```

Démarrage :

```bash
ollama serve
```

---

# Variables d'environnement

Créer un fichier `.env`

```env
SECRET_KEY=

ALGORITHM=

ADMIN_USERNAME=

ADMIN_PASSWORD=
```

---

# Lancement du backend

```bash
uvicorn backend.main:app --reload
```

Documentation Swagger :

```text
http://localhost:8000/docs
```

---

# Lancement du frontend

```bash
streamlit run frontend/app.py
```

---

# Entraînement du modèle de sentiment

```bash
python backend/ml/train_sentiment_models.py
```

---

# Interface MLflow

Lancer :

```bash
mlflow ui
```

Puis ouvrir :

```text
http://localhost:5000
```

L'interface permet de visualiser :

- les expériences
- les métriques
- les paramètres
- les différents runs enregistrés

---

# Tests

```bash
pytest
```

---

# CI/CD

Le projet intègre GitHub Actions afin de :

- installer automatiquement les dépendances
- exécuter les tests
- vérifier l'intégrité du backend
- détecter les régressions

---

# Approches IA utilisées

Le projet couvre plusieurs domaines de l'intelligence artificielle :

### Machine Learning

- TF-IDF
- Logistic Regression
- Classification supervisée
- Évaluation par métriques

### Deep Learning

- DistilBERT
- Analyse de sentiment

### IA Générative

- Phi-3
- Génération de commentaires

### RAG (Retrieval-Augmented Generation)

- FAISS
- LlamaIndex
- Recherche vectorielle
- Mémoire contextuelle

### MLOps

- MLflow
- Tracking d'expériences
- Monitoring des performances

---

# Perspectives d'amélioration

- Authentification multi-utilisateurs
- Déploiement cloud
- Base vectorielle persistante
- Détection de toxicité
- Support de sentiments supplémentaires
- Monitoring avancé des modèles
- Déploiement conteneurisé
- Fine-tuning de modèles spécialisés

---

# Auteur

**Elliot Pavesi**

Projet réalisé dans le cadre de la formation Développeur IA.

---

# Licence

MIT License