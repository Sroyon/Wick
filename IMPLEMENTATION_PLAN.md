# VIRTUAL SALES ASSISTANT — Implementation Plan
## Aroma & Wick — Online Incense & Candle Store

---

## 1. Problem Statement

**Business Context:** An online incense & candle store ("Aroma & Wick") wants to improve conversion rates and customer engagement. Customers often abandon carts due to choice overload (15+ scents, 5+ product lines) and lack of personalized guidance.

**Proposed Solution:** A Virtual Sales Assistant that:
- Guides customers through product discovery (mood/occasion/scent-based)
- Provides instant FAQ responses (shipping, returns, ingredients)
- Simulates cart management and order tracking
- Captures analytics for the Strategy & Operations team

**Success Criteria for MVP Demo:**
- Fully local, zero internet dependency
- < 5 seconds response time for rule-based queries
- Clean, executive-presentation-ready UI
- Covers the full customer journey: Discovery → Recommendation → Cart → Checkout → Tracking

---

## 2. Tech Stack

| Layer | Technology | Rationale |
|-------|-----------|-----------|
| Frontend/App | **Streamlit** | Fastest path to interactive UI; built-in state management |
| Language | **Python 3.11+** | Team familiarity; rich ecosystem |
| Data Storage | **SQLite + Pandas** | Zero-setup, file-based, queryable |
| LLM (optional) | **Ollama + Phi-3-mini** | Fully local; toggleable via config |
| Visualization | **Plotly (via Streamlit)** | Interactive charts for analytics |
| Packaging | **requirements.txt + run.bat** | One-click launch for demo |

---

## 3. Directory Structure

```
C:\Users\Sroyon\Desktop\Incense\
├── run.bat                      # One-click launcher
├── requirements.txt             # Dependencies
├── config.yaml                  # App config (LLM toggle, etc.)
├── IMPLEMENTATION_PLAN.md       # This document
│
├── app/
│   ├── __init__.py
│   ├── main.py                  # Streamlit entry point
│   ├── ui/
│   │   ├── __init__.py
│   │   ├── sidebar.py           # Navigation + session controls
│   │   ├── chat_panel.py        # Chat interface component
│   │   ├── catalog_view.py      # Product browsing grid
│   │   ├── cart_view.py         # Cart & checkout display
│   │   ├── order_tracking.py    # Order lookup UI
│   │   └── analytics_dash.py    # Analytics dashboard
│   │
│   ├── engine/
│   │   ├── __init__.py
│   │   ├── rules_engine.py      # Intent classification + rule-based responses
│   │   ├── recommendation.py    # Preference-based product matching
│   │   ├── llm_client.py        # Ollama wrapper (optional, configurable)
│   │   └── conversation.py      # Dialogue state machine + session memory
│   │
│   ├── data/
│   │   ├── product_catalog.py   # 15-20 product definitions
│   │   ├── faq_data.py          # Store policy Q&A dataset
│   │   ├── mock_orders.py       # Pre-generated order history
│   │   └── mock_analytics.py    # 30-day mock analytics history
│   │
│   ├── models/
│   │   ├── __init__.py
│   │   ├── schemas.py           # Pydantic/DataClass models
│   │   └── session_state.py     # Streamlit session state management
│   │
│   └── utils/
│       ├── __init__.py
│       ├── formatting.py        # Price, scent, formatting helpers
│       └── logging.py           # Session logging for analytics
│
└── assets/
    ├── logo.png                 # Store logo placeholder
    └── product_images/          # Placeholder images
```

---

## 4. Data Model

### Product Catalog (15-20 items)

```
Product
├── id: str (e.g., "CNDL-001")
├── name: str
├── category: enum [Candle, Incense_Stick, Incense_Cone, Burner, Gift_Set]
├── subcategory: str (e.g., "Soy Candle", "Nag Champa")
├── scent_profile: list[str] (e.g., ["floral", "warm", "vanilla"])
├── mood_tags: list[str] (e.g., ["relaxing", "meditation", "romantic"])
├── occasion_tags: list[str] (e.g., ["birthday", "housewarming", "holiday"])
├── price: float
├── description: str (1-2 sentences)
├── in_stock: bool
└── rating: float (3.5-5.0)
```

### Session State

```
SessionState
├── user_profile: dict (preferences gathered during conversation)
│   ├── preferred_scents: list[str]
│   ├── preferred_categories: list[str]
│   ├── name: str (if shared)
│   └── intent: str (current detected intent)
├── cart: list[CartItem]
│   └── CartItem: {product_id, qty, added_at}
├── conversation_history: list[Message]
│   └── Message: {role: str, content: str, timestamp}
├── current_order: dict (for tracking simulation)
└── analytics_events: list[Event]
```

### Analytics Schema

```
AnalyticsEvent
├── session_id: str
├── event_type: enum [page_view, recommendation_click, add_to_cart, 
│                      remove_from_cart, checkout_start, order_placed,
│                      order_tracked, faq_asked]
├── product_id: str (nullable)
├── timestamp: datetime
└── metadata: dict (extra context)
```

---

## 5. Conversation Flow / Intent Classification

### Rule Engine Intents (Primary)

| Intent | Triggers | Response |
|--------|----------|----------|
| `greeting` | "hi", "hello", "hey" | Welcome + prompt to explore |
| `browse_catalog` | "show products", "what do you have", "catalog" | Display product grid |
| `recommend_by_mood` | "I want something relaxing", "for meditation" | Filter by mood_tag |
| `recommend_by_scent` | "I like floral", "woody scents" | Filter by scent_profile |
| `recommend_by_occasion` | "birthday gift", "housewarming" | Filter by occasion_tags |
| `product_detail` | "tell me about [product]" | Product detail card |
| `add_to_cart` | "I'll take it", "add to cart" | Cart update + confirmation |
| `view_cart` | "show my cart", "what's in my cart" | Cart display |
| `checkout` | "checkout", "buy now", "order" | Checkout simulation |
| `track_order` | "track my order", "where is my order" | Order lookup form |
| `faq_shipping` | "shipping", "delivery time" | Shipping policy |
| `faq_returns` | "return", "refund" | Return policy |
| `faq_hours` | "open", "store hours" | Business hours |
| `bye` | "bye", "thanks", "goodbye" | Farewell + order summary |

### LLM Fallback (when enabled via config)
- Captures queries that don't match any rule-based intent
- Uses Ollama with system prompt primed with product catalog context
- Falls back gracefully: "I'm not sure, but I can connect you with a human" if Ollama unavailable

---

## 6. Implementation Phases

### Phase 1: Foundation (Day 1)
1. Initialize project structure + `requirements.txt`
2. Create product catalog data (15-20 products with rich attributes)
3. Build FAQ dataset (shipping, returns, ingredients, store hours)
4. Implement core data models (`schemas.py`, `session_state.py`)

### Phase 2: Rule Engine + Conversation (Day 1-2)
1. Build intent classification (`rules_engine.py`) — keyword + regex matching
2. Implement dialogue state machine (`conversation.py`) — tracks session context
3. Build recommendation engine (`recommendation.py`) — tag-based filtering + scoring
4. Implement response formatting utilities

### Phase 3: Streamlit UI (Day 2-3)
1. `main.py` — App shell, layout, navigation via sidebar
2. `chat_panel.py` — Messenger-style chat with message history
3. `catalog_view.py` — Product grid with filterable cards (scent, category, price)
4. `cart_view.py` — Cart summary, quantities, simulated checkout button
5. `order_tracking.py` — Order ID input → status display
6. `analytics_dash.py` — Charts: popular products, conversion funnel, session metrics
7. `sidebar.py` — Navigation, customer profile summary, LLM toggle

### Phase 4: Analytics + Mock Data (Day 3)
1. Build `mock_analytics.py` — 30 days of synthetic event data
2. Implement analytics event logging during live session
3. Build analytics dashboard with Plotly:
   - Top 10 products by views/carts
   - Conversion funnel (Browse → Cart → Checkout)
   - Daily active sessions (mock)
   - Category distribution pie chart

### Phase 5: LLM Integration (Day 3-4) — Optional
1. Implement `llm_client.py` — Ollama REST API wrapper
2. Add config toggle in `config.yaml` and sidebar UI
3. Create system prompt with product catalog context
4. Implement graceful fallback when Ollama not running

### Phase 6: Polish & Demo Prep (Day 4)
1. CSS/theme customization for professional look
2. Build `run.bat` — single-click launcher (venv + install + streamlit run)
3. Write presentation script (step-by-step demo walkthrough)
4. Test all flows end-to-end

---

## 7. Demo Script (For Stakeholder Presentation)

The demo walks through a **complete customer journey**:

1. **Welcome** → Assistant greets, asks about mood/need
2. **Discovery** → Customer says "I want something relaxing"
3. **Recommendation** → Assistant shows 3-5 matching products (lavender candle, sandalwood incense, etc.)
4. **Details** → Customer asks about a specific product
5. **Add to Cart** → Customer adds 2 items
6. **More Shopping** → Customer asks about gift for a friend
7. **View Cart** → Show cart with items and total
8. **Checkout** → Simulated order confirmation + order ID
9. **Track Order** → Enter order ID → Shows simulated status
10. **Analytics Dashboard** → Switch to analytics tab → Show conversion funnel, popular products, session metrics

---

## 8. Key Design Decisions

| Decision | Choice | Why |
|----------|--------|-----|
| State management | `st.session_state` | Built into Streamlit, no extra deps |
| Product data | Python dicts in a module | Simple, no DB setup needed; easy to edit |
| Intent matching | `re` + keyword scoring | Predictable, no ML dependencies |
| Recommendations | Tag overlap scoring | Simple but effective demo |
| Order system | Pre-generated mock orders + session orders | Covers tracking feature without real backend |
| Analytics | Event log file + mock historical data | Shows both live + historical views |
| LLM | Configurable via `config.yaml` | Demo can run without it; toggle on if Ollama is installed |

---

## 9. Estimated Effort

| Phase | Hours | Dependencies |
|-------|-------|-------------|
| Phase 1: Foundation | 2-3h | None |
| Phase 2: Engine | 3-4h | Phase 1 |
| Phase 3: UI | 4-6h | Phase 2 |
| Phase 4: Analytics | 2-3h | Phase 1, 3 |
| Phase 5: LLM | 1-2h | Phase 2 |
| Phase 6: Polish | 2-3h | All above |
| **Total** | **14-21h** | |

---

## 10. Configuration (config.yaml)

```yaml
app:
  title: "Aroma & Wick — Virtual Sales Assistant"
  theme:
    primary_color: "#8B4513"   # Warm brown
    background_color: "#FFF8F0"  # Warm cream
    font: "serif"

llm:
  enabled: false                # Toggle LLM fallback
  provider: "ollama"
  model: "phi3:mini"
  endpoint: "http://localhost:11434"
  fallback_message: "I'm not sure about that, but I can connect you with our team!"

analytics:
  mock_history_days: 30          # Days of pre-generated data
  log_file: "data/analytics_log.json"
```
