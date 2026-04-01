from __future__ import annotations

from sqlalchemy.orm import Session

from app.database import crud
from app.tools.trend_analyzer import detect_trends, platform_trends


class SocialMediaAgent:
    def analyze(
        self,
        db: Session,
        *,
        user_id: int,
        niche: str,
        platforms: list[str],
        social_links: dict[str, str],
        goal: str,
    ) -> dict:
        keyword = niche or goal or "content growth"
        matched = detect_trends(keyword, limit=10)
        ideas = []
        for index, trend in enumerate(matched[:10], start=1):
            ideas.append(
                {
                    "rank": index,
                    "title": trend["topic"],
                    "platform": trend["platform"],
                    "hook": f"Open with a surprising truth about {trend['topic'].lower()}.",
                    "format": "Carousel / thread / short-form explainer",
                    "why_it_works": trend["angle"],
                }
            )
            crud.create_trend(
                db,
                platform=trend["platform"],
                topic=trend["topic"],
                popularity_score=trend["score"],
                trend_source=trend["source"],
            )
        linkedin_post = (
            f"I've been studying {keyword} closely, and one pattern stands out: "
            f"the creators growing fastest are turning messy workflows into repeatable systems.\n\n"
            f"Here are 3 moves I'm focusing on next:\n"
            f"1. Sharper hooks\n2. More specific examples\n3. Faster feedback loops\n\n"
            f"What are you seeing in your niche?"
        )
        twitter_post = (
            f"{keyword.title()} is easier to grow with when you stop chasing volume and start shipping repeatable angles.\n\n"
            f"One framework > ten random posts.\n\n"
            f"What's the strongest content format in your niche right now?"
        )
        trending_videos = [
            {
                "title": f"{trend['topic']} breakdown",
                "reason": trend["angle"],
                "platform": "YouTube",
            }
            for trend in platform_trends("YouTube", limit=4)
        ]
        crud.create_agent_log(
            db,
            user_id=user_id,
            agent_name="social_media_agent",
            task="social_profile_analysis",
            result=f"Built 10 social content ideas for {keyword}",
        )
        crud.create_notification(
            db,
            user_id,
            "Social strategy ready",
            f"The social media agent prepared fresh content ideas for '{keyword}'.",
        )
        return {
            "keyword": keyword,
            "goal": goal,
            "platforms": platforms,
            "social_links": social_links,
            "ideas": ideas,
            "linkedin_post": linkedin_post,
            "twitter_post": twitter_post,
            "trending_videos": trending_videos,
        }
