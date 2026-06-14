# 🕯️ Aroma & Wick — Virtual Sales Assistant

**Conversational AI for Premium Fragrance E-Commerce**

Aroma & Wick is an intelligent sales assistant that guides customers through product discovery, provides personalised scent recommendations, manages cart & checkout, tracks orders, and delivers actionable analytics — all powered by a local, zero-dependency Python stack.

---

## Features

| Module | Capability |
|--------|-----------|
| **💬 Chat** | Mood-based & scent-based product discovery via natural conversation; rule engine for predictable, sub-second responses |
| **📦 Catalog** | 24 products across Candles, Incense, Burners & Gift Sets; filter by category, sort by price; glassmorphism UI with Unsplash imagery |
| **🛒 Cart** | Live order summary (subtotal, GST, shipping thresholds); promo code field; one-click checkout |
| **📍 Order Tracking** | Order ID lookup with timeline visualisation; 20 pre-generated mock orders covering full lifecycle |
| **📊 Analytics** | 30-day historical mock data + live session events; conversion funnel, top products, daily activity, category breakdown |

---

## Tech Stack

| Layer | Choice | Rationale |
|-------|--------|-----------|
| App Framework | **Streamlit** | Fastest path to interactive UI; built-in session state |
| Language | **Python 3.11+** | Rich ecosystem, team familiarity |
| NLP / Rules | **Keyword + Regex Engine** | Predictable, zero latency, no API costs, fully local |
| Visualisation | **Plotly** (via Streamlit) | Interactive charts for analytics |
| Styling | **CSS Glassmorphism** | Premium look, responsive, dark-mode aware |
| Data | **Python dicts + mock data** | Zero-setup; runs immediately with no database |

---

## Quick Start

```bash
# One-click launcher (Windows)
run.bat

# Or manually:
python -m venv venv
venv\Scripts\pip install -r requirements.txt
venv\Scripts\streamlit run app\main.py
```

Opens at **http://localhost:8501**.

---

## Product Catalog

24 hand-curated products across 4 categories:

- **Candles** (8) — Soy, pillar, jar, tea light; ₹849–₹1,899
- **Incense** (8) — Sticks, cones, resin, smudge; ₹499–₹1,099
- **Burners** (4) — Holders, backflow, diffusers, accessories; ₹1,099–₹2,499
- **Gift Sets** (4) — Self-care, comfort, wellness, meditation bundles; ₹2,899–₹4,199

All products carry rich metadata: scent profile, mood tags, occasion tags, ratings, and Unsplash imagery.

---

## Architecture

```
Incense/
├── run.bat                  # One-click launcher
├── requirements.txt         # Dependencies
├── config.yaml              # App config (LLM toggle, theme)
├── README.md
├── WALKTHROUGH.md
│
├── app/
│   ├── main.py              # Entry point + sidebar nav
│   ├── ui/                  # Streamlit view layer
│   │   ├── chat_panel.py    # Chat interface + product carousel
│   │   ├── catalog_view.py  # Product grid with filters
│   │   ├── cart_view.py     # Cart display + checkout
│   │   ├── sidebar.py       # Navigation + profile + controls
│   │   ├── order_tracking.py# Order lookup + timeline
│   │   ├── analytics_dash.py# Plotly dashboards
│   │   └── theme.py         # CSS design system
│   ├── engine/              # Business logic
│   │   ├── conversation.py  # Dialogue state machine
│   │   ├── rules_engine.py  # Intent classification (keyword + regex)
│   │   ├── recommendation.py# Tag-based product scoring
│   │   └── llm_client.py    # Optional Ollama fallback
│   ├── data/                # Mock data layer
│   │   ├── product_catalog.py
│   │   ├── faq_data.py
│   │   ├── mock_orders.py
│   │   └── mock_analytics.py
│   ├── models/              # Data models & state
│   │   ├── schemas.py
│   │   └── session_state.py
│   └── utils/               # Helpers
│       ├── formatting.py
│       └── logging.py
└── assets/                  # Static assets
```

---

## Demo Script (10-Step Customer Journey)

1. **Welcome** — Assistant greets, prompts to explore
2. **Discovery** — Customer says "I want something relaxing"
3. **Recommendation** — 3–5 matching products displayed inline with Add to Cart
4. **Details** — Customer asks about a specific product
5. **Add to Cart** — Adds 2 items (quantity tracking)
6. **More Shopping** — Asks about a gift for a friend
7. **View Cart** — Shows cart with items, totals, shipping
8. **Checkout** — Order confirmation with order ID
9. **Track Order** — Enter order ID → status timeline
10. **Analytics** — Conversion funnel, top products, daily metrics

---

## Optional: LLM Mode

When Ollama is installed, toggle **"Enable Deep-AI (Phi-3)"** in the sidebar. The engine falls back to Ollama for queries that don't match rule-based intents, with graceful degradation if Ollama is unavailable.

```bash
ollama pull phi3:mini
```

---

## License

Internal demo & stakeholder presentation. Not for production deployment without further hardening.
