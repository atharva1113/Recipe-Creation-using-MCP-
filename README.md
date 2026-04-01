# 🍽️ AI Restaurant Finder (Streamlit + Ollama + MCP)

## 🚀 Overview

AI Restaurant Finder is an intelligent web application that allows users to search for restaurants using natural language queries like:

> *"Indian restaurants in Austin"*

The system leverages a local LLM (via **Ollama**) to generate structured restaurant data and displays it through a clean and interactive **Streamlit** interface.

This project demonstrates a **tool-augmented AI architecture (MCP-style)**, separating reasoning (LLM) from execution (tool layer).

---

## 🧠 Key Features

* 🔍 Natural language restaurant search
* 🤖 Powered by local LLM (LLaMA3 via Ollama) — **no API cost**
* 📊 Structured JSON output (schema enforced)
* 🖥️ Interactive Streamlit dashboard
* 📋 Dual UI:

  * Table view (overview)
  * Card view (detailed results)
* ⚡ Fast, local inference
* 🧩 Modular architecture (LLM + MCP-ready)

---

## 🏗️ Architecture

```text
User → Streamlit UI → Controller → Ollama (LLM)
                          ↓
                     MCP Layer (Extensible)
                          ↓
                  Structured JSON Output
                          ↓
                    Streamlit Rendering
```

### 🔑 Components

* **Frontend**: Streamlit
* **LLM Layer**: Ollama (LLaMA3)
* **Controller**: Python logic for orchestration
* **MCP Layer**: Tool abstraction (future integration with Playwright/APIs)
* **Data Layer**: Structured JSON schema

---

## ⚙️ Installation & Setup

### 1️⃣ Clone Repository

```bash
git clone https://github.com/your-username/ai-restaurant-finder.git
cd ai-restaurant-finder
```

---

### 2️⃣ Install Python Dependencies

```bash
pip install streamlit pandas ollama
```

---

### 3️⃣ Install Ollama

Download from: https://ollama.com/download

Then run:

```bash
ollama pull llama3
```

---

### 4️⃣ Start Ollama Server

```bash
ollama serve
```

---

### 5️⃣ Run the App

```bash
streamlit run app.py
```

---

## 🖥️ Usage

1. Open the app in your browser
2. Enter a query like:

   * *"Italian restaurants in Dallas"*
   * *"Best sushi near me"*
3. Click **Search**
4. View results in:

   * 📊 Table format
   * 🍽️ Card format

---

## 📊 Example Output

```json
[
  {
    "name": "Tarka Indian Kitchen",
    "rating": 4.5,
    "location": "Austin, TX",
    "cuisine": "Indian"
  }
]
```

---

## 🧪 Tech Stack

* Python
* Streamlit
* Ollama (LLaMA3)
* Pandas
* JSON

---

## 🧠 Key Learnings

* Prompt engineering for **structured LLM outputs**
* Building **LLM-powered applications without APIs**
* Designing **tool-augmented architectures (MCP concept)**
* Handling **LLM hallucinations with schema enforcement**
* Developing interactive UIs using Streamlit

---

## ⚠️ Limitations

* ❌ Uses LLM-generated data (may not always be accurate)
* ❌ MCP layer is currently a placeholder (no real tool execution)
* ❌ No real-time API integration

---

## 🚀 Future Improvements

* 🔌 Integrate real APIs (Google Places / Yelp)
* 🌐 Enable live web scraping using Playwright (MCP)
* 📍 Add location-based recommendations
* 🗺️ Map visualization (Folium / Plotly)
* ⭐ Ranking & recommendation system

---

## 🎯 Project Goal

To demonstrate how LLMs can act as a **natural language interface layer**, while MCP-style architectures enable integration with real-world tools and data sources.

---

## 🤝 Contributing

Feel free to fork the repo, raise issues, or submit pull requests!

---

 📜 License

This project is open-source and available under the MIT License.



 👨‍💻 Author

Atharva Gopal Garde
Master’s Student — Business Analytics
University of Texas at Dallas

---
