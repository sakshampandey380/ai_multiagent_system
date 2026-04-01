from __future__ import annotations

import json

from sqlalchemy import select

from app.database.db import Base, SessionLocal, engine
from app.database.models import Country, Language, SocialTrend


SEED_COUNTRIES = [
    "India",
    "United States",
    "United Kingdom",
    "Canada",
    "Australia",
    "Germany",
    "Singapore",
]

SEED_LANGUAGES = [
    "English",
    "Hindi",
    "Spanish",
    "French",
    "German",
]

SEED_TRENDS = [
    {
        "platform": "LinkedIn",
        "topic": "AI automation for small business workflows",
        "popularity_score": 94,
        "trend_source": "creator_economy_watchlist",
    },
    {
        "platform": "X",
        "topic": "Behind-the-scenes build in public threads",
        "popularity_score": 89,
        "trend_source": "conversation_velocity_map",
    },
    {
        "platform": "YouTube",
        "topic": "Short-form explainer videos with strong hooks",
        "popularity_score": 91,
        "trend_source": "video_retention_signals",
    },
    {
        "platform": "Instagram",
        "topic": "Carousel storytelling with actionable frameworks",
        "popularity_score": 87,
        "trend_source": "engagement_pattern_library",
    },
]


def seed_reference_data() -> None:
    with SessionLocal() as session:
        if not session.execute(select(Language.id)).first():
            session.add_all(Language(language_name=name) for name in SEED_LANGUAGES)
        if not session.execute(select(Country.id)).first():
            session.add_all(Country(country_name=name) for name in SEED_COUNTRIES)
        if not session.execute(select(SocialTrend.id)).first():
            session.add_all(SocialTrend(**trend) for trend in SEED_TRENDS)
        session.commit()


def init_db() -> None:
    Base.metadata.create_all(bind=engine)
    seed_reference_data()
