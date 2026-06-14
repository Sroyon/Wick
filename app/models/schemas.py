from dataclasses import dataclass, field
from typing import Optional
from datetime import datetime


@dataclass
class Product:
    id: str
    name: str
    category: str
    subcategory: str
    scent_profile: list
    mood_tags: list
    occasion_tags: list
    price: float
    description: str
    in_stock: bool
    rating: float
    img: str = ""


@dataclass
class Message:
    role: str
    content: str
    timestamp: str = ""


@dataclass
class AnalyticsEvent:
    session_id: str
    event_type: str
    product_id: Optional[str] = None
    timestamp: str = ""
    metadata: dict = field(default_factory=dict)
