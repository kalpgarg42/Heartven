# Heartven 🧠

### An Empirical Analysis of Study Schedule–Energy Alignment as a Predictor of Cognitive Fatigue and Academic Stress in High School Students Using Machine Learning

Heartven is a student-led research and software project investigating whether **the timing of study sessions relative to an individual's preferred energy periods** is associated with cognitive fatigue and academic stress.

The project combines longitudinal data collection, statistical analysis, and machine learning to investigate whether **study timing alignment** provides information about cognitive fatigue beyond total study duration alone.

> **Research project — not a medical diagnostic or treatment application.**

---

## 🔬 Research Question

**Does a mismatch between a student's individual peak-energy periods and the timing of their study sessions predict higher cognitive fatigue and academic stress, beyond total study hours alone?**

### Core hypothesis

As the mismatch between a student's preferred energy period and actual study period increases:

**ΔE ↑ → Cognitive Fatigue ↑**

**ΔE ↑ → Academic Stress ↑**

A major comparison in the research is whether **energy-alignment mismatch** provides stronger predictive information than **raw study hours**.

---

## 🧩 Core Concept

Each participant first creates an individual perceived-energy profile across predefined daily time windows.

For example:

```text
Morning          → 2
Late Morning     → 3
Afternoon        → 2
Early Evening    → 5
Late Evening     → 4
Night            → 2
```

The participant's highest reported energy period becomes their individual reference point.

During daily tracking, their actual study period is compared against this baseline.

### Alignment mismatch

A simple research-derived measure is:

```text
ΔE = Peak Baseline Energy − Energy Score During Study Window
```

A larger ΔE represents greater mismatch between the participant's preferred energy level and the period in which they studied.

---

## 📊 Data Structure

### Baseline

Collected once at onboarding:

* Anonymous participant ID
* Perceived energy across six daily time windows
* Individual peak-energy window

### Daily longitudinal data

Collected once per day:

* Study timing
* Study duration
* Sleep duration
* Break frequency
* Screen time
* Self-rated energy
* Self-rated fatigue
* Self-rated academic stress
* Computer-based cognitive-performance measures

The exact variables and measurement definitions will be finalized before formal data collection.

---

## 🤖 Machine Learning & Statistics

The project will investigate whether temporal alignment provides predictive value beyond study volume.

Potential analyses include:

* Descriptive statistics
* Correlation analysis
* Multiple regression
* Standardized coefficients
* Feature importance
* Predictive modelling
* Participant-aware validation
* Model performance evaluation

Machine-learning methods will be selected based on the structure and size of the collected dataset rather than assuming a particular model in advance.

---

## 🖥️ Software

Heartven is being developed as a lightweight research application using Python.

Planned components include:

```text
Python
├── Streamlit
├── Pandas
├── Statistical analysis
└── Machine-learning models
```

The application is designed to minimize participant burden and support structured longitudinal data collection.

---

## 🔐 Privacy & Ethics

The research is designed around:

* Anonymous participant codes
* No names stored in the research dataset
* Voluntary participation
* Parental permission where required
* Participant assent
* Minimal participant burden
* No physical sensors or medical intervention

**Real participant data will only be collected after the required research approvals and consent procedures have been confirmed.**

---

## 📁 Project Structure

The project is being developed incrementally.

```text
Heartven/
│
├── app.py
├── data/
├── analysis/
├── research/
├── models/
└── README.md
```

The structure may change as the research protocol develops.

---

## 🎯 Research Goal

The long-term goal is to determine whether **personalized study-time alignment** can provide useful information about cognitive fatigue and academic stress.

If supported by the data, the findings could inform the development of a future adaptive scheduling system that recommends study periods based on an individual's observed energy patterns.

However, the research will remain **data-driven**: the hypothesis will be evaluated objectively, and the final conclusions will depend on the collected evidence.

---

## ⚠️ Current Status

**Research phase — prototype development**

Current priorities:

* Literature review
* Finalizing measurement definitions
* Designing the research protocol
* Building the data-collection application
* Testing the software with synthetic data
* Establishing the statistical analysis plan
* Confirming human-participant research requirements

---

## 👨‍🔬 Researcher

**Kalp Garg**
Grade 10 Student
Independent Student Research Project
IRIS National Science Fair 2026–27

---

## 📜 Disclaimer

Heartven is an educational research project. Its measurements and models are intended for research purposes and are **not medical diagnoses, clinical assessments, or substitutes for professional care**.
