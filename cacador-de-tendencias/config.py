"""Configuração do Caçador de Tendências (agente #1).

Regras fixas do escritório: nicho = Business rise-and-fall documentaries (canal Brandfall), idioma = inglês.
Tudo que estiver marcado com "PALPITE" é uma escolha inicial a ser ajustada com dados reais.
"""
from pathlib import Path
import os

# Chaves ficam em .env nesta pasta (não compartilhar). Ex.: YOUTUBE_API_KEY=...
_env = Path(__file__).resolve().parent / ".env"
if _env.exists():
    for _line in _env.read_text().splitlines():
        if "=" in _line and not _line.lstrip().startswith("#"):
            _k, _v = _line.split("=", 1)
            os.environ.setdefault(_k.strip(), _v.strip())

NICHE = "Business rise-and-fall documentaries"
LANGUAGE = "en"
REGION = "US"          # PALPITE: mercado EUA = maior RPM em inglês
VIDEOS_PER_DAY = 5

BASE_DIR = Path(__file__).resolve().parent
DATA_DIR = BASE_DIR / "data"
SNAPSHOT_DIR = DATA_DIR / "snapshots"   # uma coleta por arquivo, várias por dia
HANDOFF_DIR = DATA_DIR / "handoff"      # saída para o próximo agente: YYYY-MM-DD.json
HISTORY_FILE = DATA_DIR / "history.json"  # tópicos já usados (evita repetir)
HISTORY_DAYS = 14

# Buscas-semente no YouTube. Cada search.list custa 100 unidades de cota;
# 10 buscas = 1.000 unidades por coleta. Cota padrão = 10.000/dia -> até ~9 coletas/dia.
YOUTUBE_SEED_QUERIES = [  # PALPITE: ajustar depois de ver o que traz resultado
    "why blockbuster failed", "rise and fall of a company", "business documentary",
    "what happened to", "how a company went bankrupt", "business case study",
    "biggest business mistakes", "brand collapse", "company that turned down", "business history",
]
YOUTUBE_LOOKBACK_HOURS = 48     # Shorts publicados nas últimas 48h
YOUTUBE_MAX_DURATION_SEC = 180  # Shorts podem ter até 3 min

# Palavras que definem se uma hashtag/vídeo pertence ao nicho (filtro local).
# Usado principalmente no TikTok, onde a lista de hashtags populares é geral.
NICHE_KEYWORDS = [  # PALPITE (canal Brandfall)
    "business", "company", "brand", "bankrupt", "bankruptcy", "ceo", "startup", "revenue",
    "profit", "stock", "acquisition", "merger", "retail", "store", "stores", "rise and fall",
    "collapse", "failed", "failure", "what happened to", "documentary", "case study", "empire",
    "billion", "million", "market", "competitor", "netflix", "blockbuster", "kodak", "nokia",
    "blackberry", "toys r us", "sears", "mistake", "decision", "history", "industry", "corporate",
    "comeback",
]

# Opcional: só se um dia quiser usar a API do Claude (`select --use-claude-api`).
# O padrão é a escolha ser feita por uma sessão do Claude lendo `context` e gravando com `save`.
CLAUDE_MODEL = "claude-opus-5-5"
CLAUDE_EFFORT = "medium"
