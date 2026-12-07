# 🎬 Movie Recommender System

A content-based movie recommendation engine that suggests 5 similar movies based on
genres, keywords, plot overview, top cast, and director — served through an
interactive Streamlit web app.

![Python](https://img.shields.io/badge/Python-3.10%2B-blue)
![Streamlit](https://img.shields.io/badge/Streamlit-1.30%2B-FF4B4B)
![scikit-learn](https://img.shields.io/badge/scikit--learn-1.3%2B-F7931E)
![License](https://img.shields.io/badge/License-MIT-green)

---

## 📖 Table of Contents

- [What it does](#-what-it-does)
- [How it works](#-how-it-works)
- [Tech stack](#-tech-stack)
- [Dataset](#-dataset)
- [Project structure](#-project-structure)
- [Installation](#-installation)
- [Running the app](#-running-the-app)
- [Build the model from scratch](#-build-the-model-from-scratch)
- [Known issues](#-known-issues)
- [What makes this project interesting](#-what-makes-this-project-interesting)
- [Future improvements](#-future-improvements)
- [License](#-license)

---

## 🎯 What it does

You pick a movie from a dropdown of ~4,800 titles, and the app returns the
**5 most similar movies** — with posters, when available.

**Example:**

> Pick *The Dark Knight* → get *The Dark Knight Rises*, *Batman Begins*,
> *The Prestige*, *Inception*, *Interstellar*

It's not a "you might also like" recommender (that would need user history).
It's a **content-based recommender** — it finds movies with similar *attributes*,
not movies liked by similar *users*.

---

## 🧠 How it works

The project follows a classic **information-retrieval pipeline**:
