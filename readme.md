# YouTube AI Comment Generator

Application d'intelligence artificielle permettant d'analyser une vidéo YouTube, d'en extraire le contenu principal puis de générer automatiquement un commentaire cohérent en fonction d'un sentiment souhaité.

Le projet combine plusieurs approches modernes de l'IA :

* Machine Learning supervisé
* NLP (Natural Language Processing)
* Large Language Models (LLM)
* Retrieval-Augmented Generation (RAG)
* MLOps
* Développement Full Stack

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

* Extraction automatique des sous-titres
* Nettoyage du texte
* Découpage et indexation du contenu

## Résumé automatique

Utilisation du modèle :

* Phi-3 (Ollama)

afin de produire un résumé concis du contenu de la vidéo.

## Génération de commentaires

Le système génère automatiquement un commentaire :

* naturel
* réaliste
* cohérent avec le contenu
* adapté au sentiment demandé

## Validation automatique

Chaque commentaire généré est analysé par un modèle de classification supervisé basé sur :

* TF-IDF
* Linear SVM

Le commentaire généré est vectorisé puis classifié afin de vérifier que son sentiment correspond bien à celui demandé par l'utilisateur.

Si le sentiment détecté ne correspond pas au sentiment attendu, le système effectue automatiquement une nouvelle génération.

Cette logique correspond à une boucle agentique simple :

```text
Generate
   ↓
Validate
   ↓
Retry
```

## Mémoire vectorielle (RAG)

Le projet utilise deux mécanismes RAG complémentaires.

### RAG Transcript

* Sentence Transformers (MiniLM)
* FAISS
* LlamaIndex

La transcription Youtube est transformée en embeddings puis indexée afin de retrouver les passages les plus pertinents avant la phase de résumé.

### RAG Commentaires

* Sentence Transformers (MiniLM)
* FAISS
* LlamaIndex

Un second index vectoriel est construit à partir d'un dataset de commentaires Youtube annotés.

La recherche est réalisée à partir :

* du résumé de la vidéo
* du sentiment demandé

afin de récupérer des exemples contextuellement proches qui serviront à guider la génération du commentaire.

Cette approche permet d'obtenir des commentaires plus pertinents et mieux adaptés au sujet traité.

---

# Architecture

```text
Vidéo YouTube
        │
        ▼
Youtube Transcript API
        │
        ▼
Embeddings MiniLM
        │
        ▼
FAISS
(RAG Transcript)
        │
        ▼
Contexte pertinent
        │
        ▼
Phi3
(Résumé)
        │
        ▼
Résumé + Sentiment
        │
        ▼
FAISS
(RAG Commentaires)
        │
        ▼
Exemples similaires
        │
        ▼
Phi3
(Génération)
        │
        ▼
TF-IDF + Linear SVM
(Validation)
        │
        ▼
Commentaire final
```

---

# Machine Learning

En complément du pipeline principal, plusieurs modèles de classification ont été évalués afin d'identifier la meilleure approche pour l'analyse de sentiment.

## Pipeline d'entraînement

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
Modèles supervisés
(Logistic Regression / Linear SVM)
      │
      ▼
Évaluation
```

## Métriques utilisées

* Accuracy
* Precision
* Recall
* F1-Score

Ces métriques permettent d'évaluer la qualité de classification des commentaires positifs et négatifs.

---

# MLOps

Le suivi des expérimentations est réalisé avec :

* MLflow

Les métriques enregistrées incluent :

* Accuracy
* Precision
* Recall
* F1-Score

MLflow permet :

* le suivi des entraînements
* la comparaison des expérimentations
* la reproductibilité des résultats
* le monitoring des performances des modèles

---

# Technologies utilisées

## Backend

* FastAPI
* Python
* SQLAlchemy
* SQLite

## Frontend

* Streamlit

## Intelligence Artificielle

* Phi-3
* Ollama
* Sentence Transformers
* Linear SVM
* TF-IDF

## RAG

* FAISS
* LlamaIndex
* MiniLM (all-MiniLM-L6-v2)

## Machine Learning

* Scikit-Learn
* Linear SVM
* Logistic Regression
* TF-IDF

## MLOps

* MLflow

## Qualité logicielle

* Pytest
* GitHub Actions

## Monitoring

* Logs applicatifs
* Uptime Kuma
* GitHub Issues

---

# Structure du projet

```text
YoutubeComment/
│
├── backend/
│   ├── ml/
│   ├── services/
│   ├── utils/
│   └── main.py
│
├── frontend/
│   ├── views/
│   ├── auth.py
│   └── app.py
│
├── data/
│
├── tests/
│
├── logs/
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

# Entraînement des modèles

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

* les expériences
* les métriques
* les paramètres
* les différents runs enregistrés

---

# Tests

```bash
pytest
```

---

# CI/CD

Le projet intègre GitHub Actions afin de :

* installer automatiquement les dépendances
* exécuter les tests
* vérifier l'intégrité du backend
* détecter les régressions

---

# Approches IA utilisées

## Machine Learning

* TF-IDF
* Linear SVM
* Logistic Regression
* Classification supervisée
* Évaluation par métriques

## IA Générative

* Phi-3
* Résumé automatique
* Génération de commentaires

## RAG

* Embeddings MiniLM
* FAISS
* LlamaIndex
* Recherche vectorielle
* Mémoire contextuelle

## NLP

* Youtube Transcript API
* Nettoyage de texte
* Analyse de sentiment

## MLOps

* MLflow
* Tracking d'expériences
* Comparaison de modèles

---

# Perspectives d'amélioration

* Authentification multi-utilisateurs
* Déploiement cloud
* Base vectorielle persistante
* Détection de toxicité
* Support de sentiments supplémentaires
* Monitoring avancé des modèles
* Déploiement conteneurisé
* Fine-tuning de modèles spécialisés

---

# Auteur

**Elliot Pavesi**

Projet réalisé dans le cadre de la formation Développeur IA.

---

# Licence

MIT License
