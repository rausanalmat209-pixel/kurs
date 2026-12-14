## Жазба #3 — Қоршаған орта айнымалылары (.env және .env.example)
 `ENVIRONMENT=local`, `CORS_ORIGINS=["http://localhost:3000"]`, `POSTGRES_USER=qadam`, `POSTGRES_PASSWORD=your-password`, `POSTGRES_DB=qadam` айнымалыларын қосу.
 Жоба түбірінде `.env` және `.env.example` файлдарын жасау пайдаланушымен расталды (`yes`).
`.env` және `.env.example` файлдары құрылып, айнымалылар жазылды.

| Қабат | 1-әрекет: не істейді? | 2-әрекет: не істейді? |
|---|---|---|
| Router | Ойын туралы сұранысты қабылдайды | Қолданушы профилін ашады |
| Schema | Қолданушы мәліметтерін тексереді | Жауап форматын анықтайды |
| Service | Ойын логикасын басқарады | Тапсырмаларды өңдейді |
| Repository | Қолданушы деректерін алады | Ойын нәтижелерін сақтайды |
| Model | Қолданушы кестесі | Ойын нәтижелері кестесі |
| Қате-HTTP | Қате сұранысты анықтайды | Қате туралы хабарлама береді |

- Router-де SQL жазылмайды.
- Service ішінде HTTPException қолданылмайды.
- Құпия ақпарат тек .env файлында сақталады.

## Жазба #4 — Қадам жобасының қабат картасы (docs/layers.md)
- **Промпт:** Қадам жобасының қабат картасы кестесін (`Router`, `Schema`, `Service`, `Repository`, `Model`, `Қате-HTTP`) және 3 негізгі архитектуралық ережені қосу.
- **Шешім:** `docs/layers.md` файлын жасау және ережелерді `AGENTS.md` мен `PROMPTS_LOG.md` файлдарына енгізу расталды (`yes`).
- **Нәтиже:** `docs/layers.md` құрылды, `AGENTS.md` және `PROMPTS_LOG.md` жаңартылды.

## Жазба #4 — Қадам жобасының қабат картасы (docs/layers.md)
- **Промпт:** Қадам жобасының қабат картасы кестесін (`Router`, `Schema`, `Service`, `Repository`, `Model`, `Қате-HTTP`) және 3 негізгі архитектуралық ережені қосу.
- **Шешім:** `docs/layers.md` файлын жасау және ережелерді `AGENTS.md` мен `PROMPTS_LOG.md` файлдарына енгізу расталды (`yes`).
- **Нәтиже:** `docs/layers.md` құрылды, `AGENTS.md` және `PROMPTS_LOG.md` жаңартылды.

## Жазба #5 — Жобаны пайдалануға дайын ету
- **Промпт:** «пайдалануға дайын етші»
- **Шешім:** Жоспар ұсынылып, пайдаланушыдан рұқсат алынды (`ия`).
- **Нәтиже:** `docs/layers.md` қабат картасына сәйкес `backend/` (`Router`, `Schema`, `Service`, `Repository`, `Model`, `Қате-HTTP`, `Ollama LLM`), `pytest` тесттері, `docker-compose.yml` және `README.md` іске қосу нұсқаулығы жасалды.


## Жазба #6 — Жобаны GitHub-қа жүктеу
- **Промпт:** GitHub-та жаңа репозиторий ашып, жобаны сонда жіберу.
- **Шешім:** Пайдаланушы тікелей рұқсат берді («быстро делай как сквзвно и надо создать репо и отправь этот проект!»).
- **Нәтиже:** GitHub репозиториі құрылып, жоба файлдары жүктелді (`.env` және құпия токендер Git-ке қосылған жоқ).

## Жазба #7 — CareerMap жобасының мәселесін тұжырымдау (docs/problem.md)
- **Промпт:** `docs/problem.md` файлын құрып, CareerMap стартап жобасының мәселесін 4 бөлім бойынша («Кімнің мәселесі?», «Мәселе», «Гипотезалар», «MVP-ге кірмейді») толтыру.
- **Шешім:** Пайдаланушыдан нақтылаушы сұрақтарға жауап алынып, жоспар бекітілді (`ия`).
- **Нәтиже:** `docs/problem.md` файлы Markdown форматында жасалды және `PROMPTS_LOG.md` жаңартылды.

## Жазба #8 — docs/problem.md файлын сыни талдау нәтижесі бойынша жаңарту
- **Промпт:** `docs/problem.md` файлын сыни көзқараспен тексеру және 3 нақтылаушы сұраққа берілген жауаптарды (1: барлық мамандықтағы студенттер, 2: интервьюден өте алмай қалған кезде, 3: университетке 2–3 млн тг төлеп оқыған соң) енгізу.
- **Шешім:** Жоспар пайдаланушымен расталды (`ия`).
- **Нәтиже:** `docs/problem.md` файлы шешімдерден (AI/сайт/тест) тазартылып, бес негізгі бөлікпен және «Mom Test» сұхбат сұрақтарымен жаңартылды.

## Жазба #9 — CareerMap User Stories құру (docs/user-stories.md)
- **Промпт:** `docs/user-stories.md` файлын ашып, `US-1` – `US-6` User Stories кестесін (`MoSCoW`, `Тексеру шарты`) және «MVP шегі» бөлімін жазу. Басқа файлдарға өзгеріс енгізбеу.
- **Шешім:** Пайдаланушы `docs/user-stories.md` және `PROMPTS_LOG.md` файлдарымен ғана жұмыс істеуге рұқсат берді.
- **Нәтиже:** `docs/user-stories.md` жасалды және `PROMPTS_LOG.md` жаңартылды.

## Жазба #10 — Бүгінгі жаңа файлдарды GitHub-қа жүктеу
- **Промпт:** Бүгінгі жаңа файлдарды (`docs/problem.md`, `docs/user-stories.md`, `PROMPTS_LOG.md`) GitHub-қа жіберу.
- **Шешім:** Пайдаланушы тек жаңа файлдарды жіберуді растады («жаңа файлдарды ғана ия»).
- **Нәтиже:** `docs/problem.md`, `docs/user-stories.md` және `PROMPTS_LOG.md` коммитке қосылып, GitHub репозиториіне жүктелді.


## Жазба #11 — Негізгі объект (University) үшін Schema және Repository қабаттарын құру
- **Промпт:** Негізгі объект үшін екі қабат жасау: `schemas/<object>.py` (`<Object>Create`, `<Object>Update`, `<Object>Read`) және `repositories/<object>_repository.py` (`list`, `get`, `create`, `save`, `delete`). Тек SQLAlchemy, `HTTPException` және бизнес-ережелерсіз. Service пен router жазылмайды. Алдымен жоспар ұсынылып, рұқсат алынды.
- **Шешім:** Пайдаланушы жоспарды бекітіп, рұқсат берді («да»).
- **Нәтиже:** 
  - `backend/app/models/university.py` моделі құрылды.
  - `backend/app/schemas/university.py` (`UniversityCreate`, `UniversityUpdate`, `UniversityRead`) схемалары жасалды (`id`, `owner`, `status` клиенттен қабылданбайды, `from_attributes=True` бапталды).
  - `backend/app/repositories/university_repository.py` (`list`, `get`, `create`, `save`, `delete`) репозиторийі жасалды (тек SQLAlchemy, бизнес-ережелер мен `HTTPException` жоқ).

## Жазба #12 — Жобаны жаңа GitHub репозиториіне (rausanalmat209-pixel/kurs) жүктеу
- **Промпт:** «[rausanalmat209-pixel/kurs](https://github.com/rausanalmat209-pixel/kurs) проект скинь сюда»
- **Шешім:** Пайдаланушының тікелей бұйрығымен өзгерістер коммитке қосылып, қашықтағы репозиторийге жіберіледі.
- **Нәтиже:** GitHub қашықтағы сілтемесі `https://github.com/rausanalmat209-pixel/kurs.git` орнатылып, проект push жасалды.

## Жазба #13 — Keycloak realm конфигурациясын (keycloak/realm-quizai.json) құру
- **Промпт:** Keycloak realm конфигурациясының қысқартылған және қате конспектісі беріліп, оны дұрыс JSON форматында құру ұсынылды.
- **Шешім:** Пайдаланушыға түзетілген жоспар ұсынылып, рұқсат алынды («иа»).
- **Нәтиже:** `keycloak/realm-quizai.json` файлы жасалды:
  - `realm: "quizai"`, `registrationAllowed: true`, `accessTokenLifespan: 300`
  - Рөлдер: `student`, `teacher`, `admin`, әдепкі composite рөлі: `default-roles-quizai` -> `student`
  - Клиент: `quizai-web` (`publicClient`, `pkce.code.challenge.method: "S256"`, `oidc-audience-mapper` арқылы `quizai-api` аудиториясы)
  - Жергілікті қолданушылар: `student@demo.kz`, `teacher@demo.kz`, `admin@demo.kz`

## Жазба #14 — Жергілікті LLM клиенті мен Health тексеруді қосу
- **Промпт:** `config.py` (llm_provider, llm_base_url, llm_model, llm_timeout_seconds), `.env.example`, `app/llm/client.py` (`LLMError`, `LLMClient` Protocol, `OllamaClient.generate_json` POST /api/chat temperature 0.2 format timeout, status up/model-missing/down, `FakeLLMClient`, `get_llm_client()`), `health.py` (`services: {"llm": status}`). Жаңа кітапхана қоспау. Алдымен жоспар ұсынылып, рұқсат алынды.
- **Шешім:** Пайдаланушы жоспарды бекітіп, рұқсат берді («иа»).
- **Нәтиже:**
  - `backend/app/core/config.py` ішінде `LLM_PROVIDER`, `LLM_BASE_URL`, `LLM_MODEL`, `LLM_TIMEOUT_SECONDS` және қасиеттері қосылды.
  - `.env.example` құпиясыз жаңа LLM айнымалыларымен толықтырылды.
  - `backend/app/llm/client.py` іске асырылды (`LLMError`, `LLMClient`, `OllamaClient`, `FakeLLMClient`, `get_llm_client`).
  - `backend/app/routers/health.py` роутері жасалып, `GET /health` жауабында `services: {"llm": ...}` қайтарылатын болды, `main.py`-ге қосылды.

## Жазба #15 — Шекаралық мәндер тесттерін (backend/tests/test_boundaries.py) құру
- **Промпт:** `backend/tests/test_boundaries.py` файлын `@pytest.mark.parametrize` арқылы жазу (шекарадан тыс -> `422` және `detail[0].loc[-1]`, шекараның өзі -> `200`, анық `ids`, нақты LLM/Keycloak шақырмау, кодты тестке бейімдемеу). Алдымен жоспар көрсетіліп, рұқсат алынды.
- **Шешім:** Жоспарда `docs/ai-feature-spec.md`, `docs/api.md`, `backend/tests/conftest.py` және auth-қорғалған endpoint-тер жобада әлі жоқ екені ескертілді; пайдаланушы рұқсат берген соң («иа») қолда бар схемалар мен endpoint-тер бойынша шекаралық тесттер жазылды.
- **Нәтиже:** `backend/tests/test_boundaries.py` файлында `POST /api/v1/game/submit` (`GameSubmitRequest`) және `UniversityCreate` / `UniversityUpdate` схемаларының шекаралық мәндеріне арналған `@pytest.mark.parametrize` тесттері жасалды. Қолданба коды өзгертілген жоқ.

## Жазба #16 — Next.js клиент негізін (web/lib/auth.ts, web/lib/api.ts, web/next.config.ts) құру
- **Промпт:** `web/` клиентінің негізін жасау: `lib/auth.ts` (`keycloak-js`, `pkceMethod: "S256"`, `GET /api/auth/config` баптауы, токен тек жадта, әр сұраныс алдында `updateToken(30)`), `lib/api.ts` (`request()`: Bearer, JSON, `!res.ok` -> status + detail қатесі, `/api/...` салыстырмалы жолдары), `next.config.ts` (`rewrites` -> FastAPI), жеке логин формасынсыз және кодта бекітілген адрестер мен құпияларсыз. Алдымен жоспар көрсетіліп, рұқсат алынды.
- **Шешім:** Пайдаланушы жоспарды бекітті («да»).
- **Нәтиже:**
  - `web/package.json` ішіне `keycloak-js` орнатылды.
  - `web/lib/auth.ts`, `web/lib/api.ts` және `web/next.config.ts` файлдары жасалды.
  - `.env.example` файлына `BACKEND_URL` үлгісі қосылды.

## Жазба #17 — Docker Compose, Nginx, Web Dockerfile және Alembic конфигурациясы
- **Промпт:** `docker-compose.yml` (`db`, `migrate`, `api`, `keycloak`, `web`, `nginx`), `nginx/default.conf`, `web/Dockerfile`, `backend/Dockerfile`, `web/next.config.ts` (`standalone`), `.env.example` (`<placeholder>`), `README.md` жазу. Құпия мәндерсіз (`${...}`), `:latest` тегінсіз, `db` тек `127.0.0.1`, `api` мен `keycloak` сыртқа жабық, `nginx` жалғыз ашық порт `${HTTP_PORT}`. Алдымен жоспар көрсетіліп, рұқсат алынды.
- **Шешім:** Пайдаланушы жоспарды бекітті («иа»). `.env` файлы оқылған жоқ.
- **Нәтиже:**
  - `backend/Dockerfile`, `backend/alembic.ini`, `backend/alembic/env.py` және `0001_initial_tables.py` миграциясы жасалды; `health.py` ішіне `/api/health` қосылды.
  - `web/next.config.ts` ішінде `output: "standalone"` қосылды, `web/Dockerfile` multi-stage build ретінде жасалды.
  - `nginx/default.conf` (`/api/`, `/auth/`, `/`) және `docker-compose.yml` 6 сервиспен бапталды.
  - `.env.example` және `README.md` жаңартылды.

## Жазба #18 — README.md файлына Docker Compose командаларының анықтамалығын қосу
- **Промпт:** Docker Compose басқару командаларының тізімі (`up --build -d`, `ps -a`, `logs -f`, `exec db psql`, `down`, `down -v`) беріліп, рұқсат сұрамай орындамау ескертілді.
- **Шешім:** Жоспар ұсынылып, пайдаланушыдан рұқсат алынды («иа»).
- **Нәтиже:** `README.md` файлына түзетілген Docker Compose командаларының анықтамалық кестесі қосылды.

## Жазба #19 — README.md басына «Жылдам бастау» бөлімін қосу
- **Промпт:** `README.md` басындағы Docker бөлімін Python, Node, PostgreSQL жоқ компьютерге арналған «Жылдам бастау» бөлімімен алмастыру (талаптар, 3 команда, адрестер, демо кіру құпиясөзсіз — «оқытушыдан», `LLM_PROVIDER=fake`, `down` және `⚠️ down -v`). `.env`-ті оқымау, алдымен жоспар көрсету.
- **Шешім:** Жоспар ұсынылып, пайдаланушыдан рұқсат алынды («иа»). `.env` файлы оқылған жоқ.
- **Нәтиже:** `README.md` файлы «Жылдам бастау» бөлімімен жаңартылды, демо пайдаланушылар құпиясөзінсіз көрсетілді.

## Жазба #20 — `mansur0xx/kursss.git` (EduPlatform / QuizAI) жобасын көшіру және GitHub-қа жүктеу
- **Промпт:** `https://github.com/mansur0xx/kursss.git` репозиторийін алып, тексеріп, пайдаланушының GitHub репозиторийіне (`rausanalmat209-pixel/kurs.git`) салу.
- **Шешім:** Алдымен бұрынғы локалды жұмыстар `backup-qadam` веткасына сақталып, GitHub-қа жіберілді. Содан кейін жоспар бекітіліп («иа»), `kursss.git` жобасы `main` веткасына көшірілді.
- **Нәтиже:**
  - `backup-qadam` веткасына ескі жоба сақталды.
  - `main` веткасына `kursss.git` (`backend/`, `web/`, `worker/`, `keycloak/`, `nginx/`, `docs/`, `docker-compose.yml`) толық көшірілді.
  - `README.md` ішіндегі `git clone` сілтемесі `https://github.com/rausanalmat209-pixel/kurs.git` мекенжайына жаңартылды, `.gitignore` ішінде `.operator-notes.md` сақталды.

## Жазба #21 — Жобаны жаңа GitHub репозиториіне (`rausanalmat209-pixel/course.git`) жүктеу
- **Промпт:** `https://github.com/rausanalmat209-pixel/course.git`
- **Шешім:** Пайдаланушының сұрауымен `main` веткасы (`kursss` / EduPlatform жобасы) жаңа `course.git` репозиториіне `push` жасалады.
- **Нәтиже:** `course` remote қосылып, `main` веткасы `https://github.com/rausanalmat209-pixel/course.git` репозиториіне жүктелді.
