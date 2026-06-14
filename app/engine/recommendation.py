from app.data.product_catalog import get_products


def recommend_by_mood(moods, limit=5):
    products = get_products()
    scored = []
    for p in products:
        score = sum(1 for m in moods if m in p.mood_tags)
        if score > 0:
            scored.append((score, p))
    scored.sort(key=lambda x: (-x[0], -x[1].rating))
    return [p for _, p in scored[:limit]]


def recommend_by_scent(scents, limit=5):
    products = get_products()
    scored = []
    for p in products:
        score = sum(1 for s in scents if s in p.scent_profile)
        if score > 0:
            scored.append((score, p))
    scored.sort(key=lambda x: (-x[0], -x[1].rating))
    return [p for _, p in scored[:limit]]


def recommend_by_occasion(occasions, limit=5):
    products = get_products()
    scored = []
    for p in products:
        score = sum(1 for o in occasions if o in p.occasion_tags)
        if score > 0:
            scored.append((score, p))
    scored.sort(key=lambda x: (-x[0], -x[1].rating))
    return [p for _, p in scored[:limit]]


def recommend_for_profile(user_profile, limit=5):
    preferences = []
    preferences.extend(user_profile.get("preferred_scents", []))
    preferences.extend(user_profile.get("preferred_categories", []))

    if not preferences:
        return get_products()[:limit]

    products = get_products()
    scored = []
    for p in products:
        score = 0
        for pref in preferences:
            if pref in p.scent_profile:
                score += 2
            if pref in p.mood_tags:
                score += 1.5
            if pref in p.occasion_tags:
                score += 1
            if pref.lower() == p.category.lower():
                score += 1
        if score > 0:
            scored.append((score, p))
    scored.sort(key=lambda x: (-x[0], -x[1].rating))
    return [p for _, p in scored[:limit]]


def hybrid_recommend(moods=None, scents=None, occasions=None, limit=5):
    products = get_products()
    scored = {p.id: 0 for p in products}
    moods = moods or []
    scents = scents or []
    occasions = occasions or []

    for p in products:
        if moods:
            scored[p.id] += sum(2 for m in moods if m in p.mood_tags)
        if scents:
            scored[p.id] += sum(3 for s in scents if s in p.scent_profile)
        if occasions:
            scored[p.id] += sum(2 for o in occasions if o in p.occasion_tags)

    ranked = [(scored[p.id], p) for p in products if scored[p.id] > 0]
    ranked.sort(key=lambda x: (-x[0], -x[1].rating))
    return [p for _, p in ranked[:limit]]
