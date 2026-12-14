# Қадам (Проект-тест) — FastAPI + Next.js

Бұл жоба — оқу процесін, ойын/тестілеуді және жергілікті LLM (Ollama) мүмкіндіктерін біріктіретін веб-қосымша.

## Жылдам бастау

Python, Node.js және PostgreSQL орнатылмаған компьютерде жобаны толық іске қосу нұсқаулығы.

### Алдын ала талаптар
- **Docker Desktop** (Windows жүйесінде **WSL 2** қосулы болуы тиіс)
- **Git**
- **Жүйелік талаптар:** кемінде **8 ГБ RAM** (16 ГБ ұсынылады) және **10–15 ГБ** бос диск орны

### 1. Репозиторийді көшіру
```bash
git clone https://github.com/rausanalmat209-pixel/kurs.git
cd kurs
```

### 2. `.env` файлын баптау
```bash
cp .env.example .env
# Windows PowerShell үшін:
# Copy-Item .env.example .env
```
Ашылған `.env` файлында `<placeholder>` орындарын міндетті түрде толтырыңыз:
- `POSTGRES_PASSWORD` — дерекқордың жергілікті құпиясөзі
- `KC_BOOTSTRAP_ADMIN_PASSWORD` — Keycloak әкімшісінің құпиясөзі

> **Әлсіз компьютер үшін:** `.env` файлында `LLM_PROVIDER=fake` мәнін қалдырыңыз — жоба ауыр Ollama моделін жүктемей-ақ жұмыс істейді.

### 3. Жобаны жинау және іске қосу
```bash
docker compose up --build
```
*(Фонда іске қосу үшін `-d` жалаушасын қосыңыз: `docker compose up --build -d`).*

### Ашылатын адрестер
- **Веб-қосымша:** `http://localhost/`
- **API құжаттамасы (Swagger UI):** `http://localhost/api/docs`
- **API және LLM күйі:** `http://localhost/api/health`
- **Keycloak:** `http://localhost/auth`
- **PostgreSQL (`db`):** тек жергілікті `127.0.0.1:${POSTGRES_PORT}`

### Демо кіру (Keycloak realm)
Жүйеге кіру үшін алдын ала бапталған демо пайдаланушыларды қолдануға болады:
- `student@demo.kz` (`student` рөлі)
- `teacher@demo.kz` (`teacher` рөлі)
- `admin@demo.kz` (`admin` рөлі)

Құпиясөздер қауіпсіздік мақсатында құжаттамаға жазылмаған — **құпиясөздерді оқытушыдан сұраңыз**.

### Тоқтату
- Контейнерлерді тоқтату және өшіру (деректер сақталады):
  ```bash
  docker compose down
  ```
- ⚠️ **Назар аударыңыз:** Барлық контейнерлермен бірге дерекқордағы (`volume`) бүкіл деректі толық өшіру:
  ```bash
  docker compose down -v
  ```

### Docker Compose негізгі командалары

| Команда | Сипаттамасы |
|---|---|
| `docker compose up --build -d` | Барлық образдарды жинап, фонда іске қосу |
| `docker compose ps -a` | Контейнерлер күйін көру (`healthy`, `Exited (0)`, `Restarting`) |
| `docker compose logs -f api migrate` | Бір немесе бірнеше сервистің логтарын бақылау |
| `docker compose exec db psql -U qadam qadam` | Контейнер ішіндегі PostgreSQL-ге кіру (пароль сұрамайды; `.env`-де басқа пайдаланушы/ДБ болса соны көрсетіңіз) |
| `docker compose down` | Контейнерлерді тоқтатып өшіру (volume деректері сақталады) |
| `docker compose down -v` | Контейнерлермен бірге volume-ды да өшіру (**барлық дерек жоғалады**, абай болыңыз) |

## Жергілікті әзірлеу (Compose-сыз)

### Backend (FastAPI)
```bash
cd backend
python -m venv .venv
# Windows PowerShell:
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
uvicorn app.main:app --reload
```
Swagger UI: `http://localhost:8000/docs`

### Тесттерді тексеру (pytest)
```bash
cd backend
pytest
```
