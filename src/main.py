from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import random
import asyncio

app = FastAPI(title="AI Image Guesser API")

# 1. Base de datos "Fake"
IMAGES = [
    {"id": 1, "url": "https://pbs.twimg.com/media/HGddzvhWQAAJZu6?format=jpg&name=large", "is_ai": False},
    {"id": 2, "url": "https://upload.wikimedia.org/wikipedia/commons/thumb/2/25/Siam_lilacpoint.jpg/960px-Siam_lilacpoint.jpg", "is_ai": False},
    {"id": 3, "url": "https://upload.wikimedia.org/wikipedia/commons/thumb/4/45/WilderBuildingSummerSolstice.jpg/960px-WilderBuildingSummerSolstice.jpg", "is_ai": False},
    {"id": 4, "url": "https://pbs.twimg.com/media/HFC4fMHaUAAqHpC?format=jpg&name=large", "is_ai": True},
    {"id": 5, "url": "https://pbs.twimg.com/media/HFC4fMHaoAAPS4L?format=jpg&name=large", "is_ai": True},
    {"id": 6, "url": "https://pbs.twimg.com/media/HF9toVuWYAAzzdO?format=jpg&name=4096x4096", "is_ai": True},
]

# Modelo para validar lo que manda el usuario


class GuessRequest(BaseModel):
    id: int
    guess: bool


@app.get("/ping")
async def ping():
    return {"status": "ok"}


@app.get("/api/next")
async def get_next_image():
    """Devuelve imagen al azar con DELAY INTENCIONAL para el dashboard de New Relic"""
    await asyncio.sleep(2)  # Demora 2 segundos simulando BD lenta
    image = random.choice(IMAGES)
    # No devolvemos 'is_ai' para que el usuario no haga trampa
    return {"id": image["id"], "url": image["url"]}


@app.post("/api/guess")
async def make_guess(request: GuessRequest):
    """Verifica si el usuario adivinó. guess=True (es IA), guess=False (es humano)"""
    image = next((img for img in IMAGES if img["id"] == request.id), None)
    if not image:
        raise HTTPException(status_code=404, detail="Imagen no encontrada")

    won = (image["is_ai"] == request.guess)
    return {
        "id": image["id"],
        "won": won,
        "correct_answer_was_ai": image["is_ai"]
    }


@app.get("/api/error")
async def trigger_error():
    """Endpoint que rompe a propósito para generar alertas/gráficos en New Relic"""
    raise Exception("Error 500 Simulado: Falla catastrófica de base de datos")
