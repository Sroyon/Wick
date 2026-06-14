import streamlit as st


def get_custom_css():
    return """
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;600&family=Playfair+Display:ital,wght@0,400;0,600;1,400&display=swap');

    :root {
        --primary: #1B4332;
        --accent: #C28B3B;
        --bg-color: #FFF8F0;
        --text-dark: #1A1A2E;
        --text-muted: #6B6B7B;
        --card-bg: rgba(255, 255, 255, 0.6);
        --card-border: rgba(255, 255, 255, 0.3);
    }

    @media (prefers-color-scheme: dark) {
        :root {
            --bg-color: #0F1714;
            --text-dark: #EAEAEA;
            --text-muted: #A0A0A0;
            --card-bg: rgba(26, 38, 33, 0.6);
            --card-border: rgba(255, 255, 255, 0.05);
        }
    }

    .stApp {
        background-color: var(--bg-color);
        font-family: 'Inter', sans-serif;
        color: var(--text-dark);
    }

    [data-testid="stHeader"] { background-color: transparent; }

    h1, h2, h3, h4, h5, h6 {
        font-family: 'Playfair Display', serif;
        color: var(--primary);
    }
    @media (prefers-color-scheme: dark) {
        h1, h2, h3, h4, h5, h6 { color: var(--accent); }
    }

    .heading-premium {
        font-family: 'Playfair Display', serif !important;
        font-weight: 600;
        color: var(--primary);
    }
    .heading-accent {
        font-family: 'Playfair Display', serif !important;
        font-weight: 600;
        color: var(--accent);
    }

    p, span, label, .stMarkdown {
        font-family: 'Inter', sans-serif !important;
        color: var(--text-dark);
    }

    .stButton > button {
        background-color: var(--primary);
        color: white;
        border-radius: 8px;
        border: none;
        padding: 0.5rem 1rem;
        font-weight: 600;
        transition: all 0.2s ease;
        width: 100%;
    }
    .stButton > button:hover {
        background-color: var(--accent);
        color: white;
        transform: translateY(-2px);
    }
    .stButton > button:focus {
        box-shadow: 0 0 0 0.2rem rgba(194, 139, 59, 0.5);
    }

    .stTextInput>div>div>input, .stSelectbox>div>div>div, .stMultiSelect>div>div>div {
        border-radius: 12px;
        border: 1px solid rgba(0,0,0,0.1);
        transition: all 0.2s ease;
    }
    .stTextInput>div>div>input:focus, .stSelectbox>div>div>div:focus-within {
        border-color: var(--accent);
        box-shadow: 0 0 0 0.2rem rgba(194, 139, 59, 0.2);
    }

    .stSlider > div > div > div > div { background-color: var(--primary); }

    .glass-card {
        background: var(--card-bg);
        backdrop-filter: blur(12px);
        -webkit-backdrop-filter: blur(12px);
        border: 1px solid var(--card-border);
        border-radius: 12px;
        padding: 1.2rem;
        box-shadow: 0 8px 32px 0 rgba(27, 67, 50, 0.05);
        transition: transform 0.3s ease;
        margin-bottom: 1rem;
    }
    .glass-card:hover { transform: translateY(-4px); }

    .product-img {
        width: 100%;
        border-radius: 8px;
        object-fit: cover;
        aspect-ratio: 1/1;
        margin-bottom: 0.8rem;
    }
    .product-title {
        font-family: 'Playfair Display', serif;
        font-size: 1.1rem;
        font-weight: 600;
        color: var(--text-dark);
    }
    .product-price {
        font-weight: 600;
        color: var(--accent);
        font-size: 1.1rem;
        margin-bottom: 0.5rem;
    }
    .product-rating { font-size: 0.9rem; margin-bottom: 0.5rem; }

    .scent-pill {
        display: inline-block;
        background-color: rgba(194, 139, 59, 0.1);
        color: var(--accent);
        padding: 0.2rem 0.6rem;
        border-radius: 20px;
        font-size: 0.75rem;
        font-weight: 600;
        margin-right: 0.3rem;
        margin-bottom: 0.2rem;
    }

    .cart-glass-card {
        background: var(--card-bg);
        backdrop-filter: blur(12px);
        -webkit-backdrop-filter: blur(12px);
        border: 1px solid var(--card-border);
        border-radius: 12px;
        padding: 1rem;
        margin-bottom: 1rem;
        transition: transform 0.2s ease;
    }
    .cart-glass-card:hover { transform: translateY(-2px); }

    [data-testid="stTabs"] [data-baseweb="tab-list"] {
        background-color: rgba(27, 67, 50, 0.05);
        border-radius: 12px;
        padding: 5px;
        gap: 5px;
    }
    [data-testid="stTabs"] [data-baseweb="tab"] {
        background-color: transparent;
        border: none;
        border-radius: 8px;
        color: var(--text-dark);
        transition: all 0.2s ease;
        font-weight: 500;
        padding: 8px 16px;
    }
    [data-testid="stTabs"] [data-baseweb="tab"][aria-selected="true"] {
        background-color: white;
        color: var(--primary);
        box-shadow: 0 2px 8px rgba(0,0,0,0.05);
    }

    [data-testid="stSidebar"] {
        background-color: rgba(27, 67, 50, 0.05);
        border-right: 1px solid var(--card-border);
    }
    [data-testid="stSidebar"] hr {
        border: 0;
        border-top: 1px solid var(--card-border);
        margin: 1rem 0;
    }

    .kpi-grid {
        display: grid;
        grid-template-columns: repeat(auto-fit, minmax(180px, 1fr));
        gap: 15px;
        margin-bottom: 25px;
    }
    .kpi-card {
        background: var(--card-bg);
        backdrop-filter: blur(12px);
        -webkit-backdrop-filter: blur(12px);
        border: 1px solid var(--card-border);
        border-radius: 12px;
        padding: 20px;
        transition: transform 0.2s ease;
        display: flex;
        flex-direction: column;
    }
    .kpi-card:hover { transform: translateY(-3px); }
    .kpi-header {
        display: flex; align-items: center; gap: 8px;
        color: var(--text-muted); font-size: 0.85rem;
        text-transform: uppercase; letter-spacing: 0.5px; margin-bottom: 10px;
    }
    .kpi-icon { color: var(--primary); font-size: 1.1rem; }
    .kpi-value { font-size: 1.8rem; font-weight: 700; color: var(--text-dark); margin: 0; }
    .kpi-trend { font-size: 0.8rem; font-weight: 500; margin-top: 5px; }
    .trend-up { color: #27ae60; }
    .trend-down { color: #e74c3c; }

    .status-badge {
        padding: 5px 12px; border-radius: 20px;
        font-size: 0.8rem; font-weight: 600; text-transform: uppercase;
    }
    .status-confirmed { background-color: #f39c12; color: white; }
    .status-processing { background-color: #3498db; color: white; }
    .status-shipped { background-color: #9b59b6; color: white; }
    .status-delivered { background-color: #27ae60; color: white; }

    .tracking-card {
        background: var(--card-bg);
        backdrop-filter: blur(12px);
        -webkit-backdrop-filter: blur(12px);
        border: 1px solid var(--card-border);
        border-radius: 12px;
        padding: 30px;
        box-shadow: 0 8px 32px 0 rgba(27, 67, 50, 0.05);
    }
    .tracking-header {
        display: flex; justify-content: space-between; align-items: center;
        margin-bottom: 25px; padding-bottom: 15px;
        border-bottom: 1px solid var(--card-border);
    }

    .timeline {
        position: relative; padding-left: 30px; margin: 30px 0;
    }
    .timeline::before {
        content: ''; position: absolute; left: 5px; top: 0;
        height: 100%; width: 2px; background-color: #e0e0e0;
    }
    .timeline-item { position: relative; padding-bottom: 25px; }
    .timeline-icon {
        position: absolute; left: -30px; top: 0;
        width: 12px; height: 12px; border-radius: 50%;
        background-color: white; border: 2px solid #ccc; z-index: 2;
    }
    .timeline-item.completed .timeline-icon {
        background-color: #27ae60; border-color: #27ae60;
    }
    .timeline-item.completed .timeline-icon::after {
        content: '\\2713'; color: white; font-size: 10px;
        display: flex; align-items: center; justify-content: center; line-height: 12px;
    }
    .timeline-item.current .timeline-icon {
        border-color: var(--accent); background-color: white;
    }
    .timeline-content { padding-left: 10px; }
    .timeline-title { font-weight: 600; color: var(--text-dark); margin: 0; font-size: 0.95rem; }
    .timeline-date { color: var(--text-muted); font-size: 0.8rem; margin-top: 2px; }
    .timeline-item:not(.completed):not(.current) .timeline-title,
    .timeline-item:not(.completed):not(.current) .timeline-date { color: #bbb; }

    ::-webkit-scrollbar { width: 8px; height: 8px; }
    ::-webkit-scrollbar-track { background: var(--bg-color); border-radius: 4px; }
    ::-webkit-scrollbar-thumb { background: rgba(27, 67, 50, 0.2); border-radius: 4px; }
    ::-webkit-scrollbar-thumb:hover { background: var(--accent); }
    ::selection { background: rgba(194, 139, 59, 0.2); color: var(--primary); }
    .chat-bubble-user {
        max-width: 80%;
        margin-left: auto;
        margin-bottom: 0.75rem;
        padding: 0.75rem 1rem;
        background-color: var(--primary);
        color: #fff;
        border-radius: 16px 16px 4px 16px;
        font-size: 0.95rem;
        line-height: 1.5;
        word-wrap: break-word;
    }
    .chat-bubble-assistant {
        max-width: 80%;
        margin-right: auto;
        margin-bottom: 0.75rem;
        padding: 0.75rem 1rem;
        background: var(--card-bg);
        border: 1px solid var(--card-border);
        border-radius: 16px 16px 16px 4px;
        font-size: 0.95rem;
        line-height: 1.5;
        color: var(--text-dark);
        word-wrap: break-word;
    }

    .welcome-message {
        text-align: center;
        font-size: 1.2rem;
        padding: 2rem 1rem 1rem;
        font-family: 'Playfair Display', serif;
        color: var(--text-dark);
        line-height: 1.6;
    }

    #MainMenu, footer { visibility: hidden; }
    .block-container { padding-top: 2rem; padding-bottom: 2rem; }
    </style>
    """
