#!/usr/bin/env bash
set -euo pipefail

cd "$(dirname "$0")"

RESEED=false
HOST="127.0.0.1:8000"

for arg in "$@"; do
  case "$arg" in
    --reseed)
      RESEED=true
      ;;
    --lan)
      HOST="0.0.0.0:8000"
      ;;
    --help|-h)
      echo "Usage: ./run.sh [--reseed] [--lan]"
      echo "  --reseed  Reset majors, 126 swipe cards, and motivational quotes"
      echo "  --lan     Bind to 0.0.0.0:8000 so devices on your Wi-Fi can connect"
      exit 0
      ;;
  esac
done

if [ -f ".env" ]; then
  set -a
  # shellcheck disable=SC1091
  source .env
  set +a
fi

if ! command -v python3 >/dev/null 2>&1; then
  echo "Error: python3 is not installed. Please install Python 3.10+ first."
  exit 1
fi

if [ ! -d "venv" ]; then
  echo "[1/4] Creating virtual environment..."
  if ! python3 -m venv venv; then
    echo "Failed to create venv. On Ubuntu/Zorin/Debian run: sudo apt install python3-venv"
    exit 1
  fi
fi

# shellcheck disable=SC1091
source venv/bin/activate

if ! python -c "import django, google.genai" >/dev/null 2>&1; then
  echo "[2/4] Installing Django + Google GenAI SDK from requirements.txt..."
  pip install --upgrade pip >/dev/null
  pip install -r requirements.txt
else
  echo "[2/4] Dependencies already installed in venv."
fi

echo "[3/4] Running migrations..."
python manage.py makemigrations finder --noinput
python manage.py migrate --noinput

CARD_COUNT=$(python -c "import os, django; os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'pb_finder.settings'); django.setup(); from finder.models import SwipeCard; print(SwipeCard.objects.count())")
MAJOR_COUNT=$(python -c "import os, django; os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'pb_finder.settings'); django.setup(); from finder.models import Major; print(Major.objects.count())")

HAS_EXPLAINER=$(python -c "import os, django; os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'pb_finder.settings'); django.setup(); from finder.models import Major; m = Major.objects.first(); print('1' if (m and isinstance(m.fallback_exercise, dict) and 'quick_explainer' in (m.fallback_exercise.get('pl') or {})) else '0')")

if [ "$RESEED" = true ] || [ "$CARD_COUNT" -lt 100 ] || [ "$MAJOR_COUNT" -eq 0 ] || [ "$HAS_EXPLAINER" = "0" ]; then
  echo "[4/4] Seeding PB majors (with beginner crash courses), 126 swipe cards, toolkits, and quotes..."
  python manage.py seed_pb
else
  echo "[4/4] Database ready ($MAJOR_COUNT majors, $CARD_COUNT cards). Pass --reseed to reset."
fi

echo ""
echo "========================================================"
echo "  PB Maker Match v5 is live!"
echo "  Open:  http://${HOST}"
echo "  Admin: http://${HOST}/admin/"
if [ -n "${GEMINI_API_KEY:-}" ] && [ "${GEMINI_API_KEY}" != "your-gemini-api-key-here" ]; then
  echo "  AI:    LIVE Gemini API enabled (${GEMINI_MODEL:-gemini-2.5-flash})"
else
  echo "  AI:    Demo Fallback Mode (set GEMINI_API_KEY in .env for Live AI)"
fi
echo "  Press Ctrl+C to stop."
echo "========================================================"
echo ""

exec python manage.py runserver "$HOST"
