from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class TrendSignal:
    topic: str
    platform: str
    score: int
    keywords: tuple[str, ...]
    angle: str
    source: str


TREND_SIGNALS = [
    TrendSignal(
        topic="AI automation for creators",
        platform="LinkedIn",
        score=95,
        keywords=("ai", "automation", "creator", "workflow", "productivity"),
        angle="showing how one tool stack saves time and raises output quality",
        source="signal_cluster_linkedin_creator_ops",
    ),
    TrendSignal(
        topic="Short-form storytelling with a hook in the first 3 seconds",
        platform="YouTube",
        score=92,
        keywords=("video", "youtube", "reel", "short", "hook", "storytelling"),
        angle="turning practical lessons into quick retention-friendly clips",
        source="signal_cluster_video_retention",
    ),
    TrendSignal(
        topic="Build in public startup diaries",
        platform="X",
        score=90,
        keywords=("startup", "build", "public", "launch", "thread", "saas"),
        angle="sharing real numbers, experiments, and lessons from each sprint",
        source="signal_cluster_founder_threads",
    ),
    TrendSignal(
        topic="Career growth frameworks with swipeable steps",
        platform="Instagram",
        score=88,
        keywords=("career", "framework", "job", "growth", "linkedin", "swipe"),
        angle="breaking big advice into repeatable carousels and punchy captions",
        source="signal_cluster_career_carousels",
    ),
    TrendSignal(
        topic="Email productivity and inbox reset systems",
        platform="LinkedIn",
        score=84,
        keywords=("email", "productivity", "communication", "workflow", "manager"),
        angle="helping busy professionals respond faster with better clarity",
        source="signal_cluster_inbox_ops",
    ),
    TrendSignal(
        topic="Educational explainers on fast-moving tech topics",
        platform="YouTube",
        score=86,
        keywords=("research", "explainer", "tech", "trend", "analysis", "ai"),
        angle="simplifying complex updates into clear frameworks and takeaways",
        source="signal_cluster_tech_explainers",
    ),
    TrendSignal(
        topic="Founder lessons from shipping every week",
        platform="LinkedIn",
        score=85,
        keywords=("founder", "shipping", "weekly", "startup", "execution"),
        angle="sharing momentum through short practical reflections and weekly lessons",
        source="signal_cluster_founder_reflections",
    ),
    TrendSignal(
        topic="Case-study reels that break down real transformations",
        platform="Instagram",
        score=83,
        keywords=("case study", "client", "results", "before", "after", "reel"),
        angle="showing proof-driven storytelling that feels concrete and trustworthy",
        source="signal_cluster_case_study_reels",
    ),
    TrendSignal(
        topic="Tutorial threads with one repeatable framework",
        platform="X",
        score=84,
        keywords=("tutorial", "framework", "thread", "process", "steps"),
        angle="turning one high-value workflow into a shareable thread series",
        source="signal_cluster_tutorial_threads",
    ),
    TrendSignal(
        topic="Behind-the-scenes system design for digital businesses",
        platform="YouTube",
        score=82,
        keywords=("system", "design", "business", "automation", "behind the scenes"),
        angle="making business operations feel transparent, visual, and teachable",
        source="signal_cluster_system_design_videos",
    ),
]


def score_topic(topic: str) -> int:
    text = topic.lower()
    score = 45
    if len(topic.split()) >= 4:
        score += 15
    if any(char.isdigit() for char in topic):
        score += 5
    keyword_matches = sum(1 for signal in TREND_SIGNALS for keyword in signal.keywords if keyword in text)
    score += min(keyword_matches * 4, 35)
    if any(word in text for word in ("how", "strategy", "plan", "ideas", "guide", "workflow")):
        score += 10
    return min(score, 100)


def detect_trends(query: str, limit: int = 6) -> list[dict]:
    lowered = query.lower()
    ranked = []
    for signal in TREND_SIGNALS:
        overlap = sum(1 for keyword in signal.keywords if keyword in lowered)
        ranked.append(
            {
                "topic": signal.topic,
                "platform": signal.platform,
                "score": signal.score + overlap * 3,
                "angle": signal.angle,
                "source": signal.source,
            }
        )
    ranked.sort(key=lambda item: item["score"], reverse=True)
    return ranked[:limit]


def platform_trends(platform: str, limit: int = 10) -> list[dict]:
    results = [
        {
            "topic": signal.topic,
            "platform": signal.platform,
            "score": signal.score,
            "angle": signal.angle,
            "source": signal.source,
        }
        for signal in TREND_SIGNALS
        if signal.platform.lower() == platform.lower()
    ]
    return results[:limit]
