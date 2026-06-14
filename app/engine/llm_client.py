import requests
import json


def query_ollama(prompt, model="phi3:mini", endpoint="http://localhost:11434"):
    try:
        response = requests.post(
            f"{endpoint}/api/generate",
            json={"model": model, "prompt": prompt, "stream": False},
            timeout=30,
        )
        if response.status_code == 200:
            return response.json().get("response", "")
    except Exception:
        pass
    return None


def build_system_prompt(product_context, faq_context, user_profile):
    product_list = "\n".join(
        f"- {p.id}: {p.name} ({p.category}) — ₹{p.price:,} — {', '.join(p.scent_profile)}"
        for p in product_context
    )
    faq_list = "\n".join(f"- {faq['question']}: {faq['answer']}" for faq in faq_context)

    return f"""You are a friendly sales assistant for Aroma & Wick, an online incense and candle store.
Your tone is warm, knowledgeable, and helpful. Keep responses concise (2-4 sentences).

STORE PRODUCTS:
{product_list}

STORE POLICIES:
{faq_list}

CUSTOMER PROFILE:
{json.dumps(user_profile, indent=2)}

Respond naturally. Recommend products when appropriate. If you don't know something, say so politely."""


def get_llm_response(user_input, product_context, faq_context, user_profile, config):
    if not config.get("enabled", False):
        return None
    try:
        system = build_system_prompt(product_context, faq_context, user_profile)
        prompt = f"{system}\n\nCustomer: {user_input}\nAssistant:"
        response = query_ollama(
            prompt,
            model=config.get("model", "phi3:mini"),
            endpoint=config.get("endpoint", "http://localhost:11434"),
        )
        if response:
            return response.strip()
    except Exception:
        pass
    return None
