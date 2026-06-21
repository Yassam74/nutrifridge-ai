# NutriFridge AI

A complete mobile application that scans your fridge, tracks ingredients, generates AI-powered meal recommendations, and plans weekly meals aligned with your fitness goals.

## Features

| Feature | Description |
|---------|----------|
| Auth | Sign up, Login, Forgot password (Supabase) |
| Profile | Age, gender, height, weight, activity level, goal |
| Fridge Scanner | Take photo → AI identifies ingredients → user edits results |
| Ingredient Manager | Add/remove ingredients, track expiration dates |
| AI Meal Generator | 5 recipes ranked by user goal, with macros & instructions |
| Calorie Tracker | Log meals, daily consumed vs remaining |
| Weekly Meal Planner | 7-day plan matching calorie target |
| Dashboard | Calorie chart, weight chart, nutrition stats |

## Tech Stack

- **Frontend:** Flutter (Clean Architecture + BLOC)
- **Backend:** FastAPI (Python, Clean Architecture)
- **Database:** Supabase (PostgreSQL)
- **AI:** OpenAI API (GPT-4o for ingredient detection & meal generation)
- **Auth:** Supabase Auth

## Project Structure

```
nutrifridge-ai/
✜── backend/          # FastAPI backend
│   ├── app/
│   │   ├── api/           # Route definitions
│   │   ├── core/          # Config, security, DI
│   │   ├── models/        # SQLAlchemy models, Pydantic schemas
│   │   ├── repositories/  # Data access layer
│   │   ├── services/      # Business logic
│   │   └── use_cases/     # Orchestration
✜── migrations/        # SQL migration scripts
├── tests/
├── requirements.txt
└── main.py
└── frontend/         # Flutter mobile app
    ├── lib/
    │   ├── core/          # Config, theme, DI, utils
    │   └── features/      # Feature modules
        ├── auth/
        ✜── profile/
        ✜── fridge/
        ├── ingredients/
        ✜── meal_generator/
        ├── calorie_tracker/
        ✜── meal_planner/
        └── dashboard/
```

## Setup

### Backend
```bash
cd backend
python -m venv venv && source venv/bin/activate
pip install -r requirements.txt
cp .env.example .env   # fill in Supabase & OpenAI keys
uvicorn main:app --reload
```

### Frontend
```bash
cd frontend
flutter pub get
flutter run
```

### Database
Run migrations from `backend/migrations/` in order:
```bash
psql $SUPABASE_DB_URL -f backend/migrations/001_schema.sql
```