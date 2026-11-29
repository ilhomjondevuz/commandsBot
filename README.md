# contentTypesBot

Aiogram 3 asosida yaratilgan Telegram bot. Loyiha Docker va Docker Compose orqali ishga tushirilishi mumkin.

## Talablar

- Docker
- Docker Compose v2
- Telegram bot tokeni

## Loyiha strukturasi

Quyidagi struktura namunaviy. `app.py` botning ishga tushirish fayli deb qabul qilingan.

```text
contentTypesBot/
├── app.py
├── loader.py
├── handlers/
├── keyboards/
├── data/
├── requirements.txt
├── .env
├── .env.example
├── Dockerfile
├── docker-compose.yml
├── .dockerignore
└── .gitignore
```

## 1. Muhit o'zgaruvchilarini sozlash

`.env.example` faylidan nusxa olib `.env` yarating:

```bash
cp .env.example .env
```

`.env` ichiga Telegram bot tokenini kiriting:

```env
BOT_TOKEN=123456789:YOUR_TELEGRAM_BOT_TOKEN
```

`.env` faylini Git'ga yuklamang.

## 2. Docker orqali ishga tushirish

Loyiha papkasida quyidagi buyruqlarni bajaring:

```bash
docker compose build
docker compose up -d
```

Loglarni ko'rish:

```bash
docker compose logs -f bot
```

Botni to'xtatish:

```bash
docker compose down
```

Kod yoki dependency o'zgarganidan keyin qayta build qilish:

```bash
docker compose up -d --build
```

## 3. Docker'siz ishga tushirish

Virtual environment yarating va faollashtiring:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

Kutubxonalarni o'rnating:

```bash
pip install -r requirements.txt
```

Botni ishga tushiring:

```bash
python app.py
```

## Eslatma

- `Dockerfile` ichidagi `CMD` `app.py` faylini ishga tushiradi. Agar loyihangizning entry point fayli `main.py` bo'lsa, `Dockerfile` oxiridagi buyruqni `CMD ["python", "main.py"]` qilib o'zgartiring.
- `requirements.txt` ichidagi versiyalarni loyihangiz ishlatayotgan kutubxonalarga moslang.
- Agar bot yuklangan fayllarni saqlasa, ularni container qayta yaratilganda yo'qotmaslik uchun `docker-compose.yml` ichida volume sozlang. Masalan: `- ./downloads:/app/downloads`.