from __future__ import annotations

from fastapi import Depends, FastAPI
from fastapi.responses import FileResponse, RedirectResponse
from fastapi.staticfiles import StaticFiles

from app.api.routes.admin_routes import router as admin_router
from app.api.routes.agent_routes import router as agent_router
from app.api.routes.auth_routes import router as auth_router
from app.api.routes.chat_routes import router as chat_router
from app.api.routes.email_routes import router as email_router
from app.api.routes.notification_routes import router as notification_router
from app.api.routes.research_routes import router as research_router
from app.api.routes.social_routes import router as social_router
from app.api.routes.user_routes import router as user_router
from app.api.routes.writing_routes import router as writing_router
from app.config import APP_NAME, STATIC_DIR, TEMPLATE_DIR
from app.database.migrations import init_db
from app.dependencies import get_optional_user


app = FastAPI(title=APP_NAME)
app.mount("/static", StaticFiles(directory=STATIC_DIR), name="static")

for router in (
    auth_router,
    admin_router,
    agent_router,
    chat_router,
    email_router,
    notification_router,
    research_router,
    social_router,
    user_router,
    writing_router,
):
    app.include_router(router)

init_db()


def _page(path: str) -> FileResponse:
    return FileResponse(TEMPLATE_DIR / path)


@app.get("/")
def root(user=Depends(get_optional_user)):
    return RedirectResponse("/journey" if user else "/login", status_code=302)


@app.get("/login")
def login_page(user=Depends(get_optional_user)):
    if user:
        return RedirectResponse("/journey", status_code=302)
    return _page("auth/login.html")


@app.get("/signup")
def signup_page(user=Depends(get_optional_user)):
    if user:
        return RedirectResponse("/journey", status_code=302)
    return _page("auth/signup.html")


@app.get("/journey")
def journey_page(user=Depends(get_optional_user)):
    if not user:
        return RedirectResponse("/login", status_code=302)
    return _page("dashboard/journey.html")


@app.get("/dashboard")
def dashboard_page(user=Depends(get_optional_user)):
    if not user:
        return RedirectResponse("/login", status_code=302)
    return _page("dashboard/user_dashboard.html")


@app.get("/agents/research")
def research_page(user=Depends(get_optional_user)):
    if not user:
        return RedirectResponse("/login", status_code=302)
    return _page("agents/research.html")


@app.get("/agents/writing")
def writing_page(user=Depends(get_optional_user)):
    if not user:
        return RedirectResponse("/login", status_code=302)
    return _page("agents/writing.html")


@app.get("/agents/social")
def social_page(user=Depends(get_optional_user)):
    if not user:
        return RedirectResponse("/login", status_code=302)
    return _page("agents/social.html")


@app.get("/agents/email")
def email_page(user=Depends(get_optional_user)):
    if not user:
        return RedirectResponse("/login", status_code=302)
    return _page("agents/email.html")


@app.get("/profile")
def profile_page(user=Depends(get_optional_user)):
    if not user:
        return RedirectResponse("/login", status_code=302)
    return _page("user/profile.html")


@app.get("/profile/edit")
def edit_profile_page(user=Depends(get_optional_user)):
    if not user:
        return RedirectResponse("/login", status_code=302)
    return _page("user/edit_profile.html")


@app.get("/settings")
def settings_page(user=Depends(get_optional_user)):
    if not user:
        return RedirectResponse("/login", status_code=302)
    return _page("user/settings.html")


@app.get("/chat")
def chat_page(user=Depends(get_optional_user)):
    if not user:
        return RedirectResponse("/login", status_code=302)
    return _page("chat/ai_chat.html")


@app.get("/health")
def health():
    return {"ok": True}
