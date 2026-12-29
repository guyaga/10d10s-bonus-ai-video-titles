"""Model names and prices come from references/models.json (one shared file). Use: from models import M, model"""
import json
from pathlib import Path

M = json.loads((Path(__file__).resolve().parent.parent / "references" / "models.json").read_text(encoding="utf-8"))


def model(role):
    """defaults role -> model id, e.g. model('vision') == 'gemini-helium'."""
    return M["defaults"][role]
