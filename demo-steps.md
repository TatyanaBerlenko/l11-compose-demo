# L11 demo — steps

Terminal in PyCharm, in this folder. Docker running.

0. Port 5433: the container `lib` is already removed on the slides Volume and Working with volumes (`docker rm -f lib`); if it is still there — `docker rm -f lib`. Old demo left? `docker compose down -v`.
1. Show `compose.yaml`, `.env` (`POSTGRES_PASSWORD=secret`), `.env.example`, `Dockerfile`.
2. `docker compose up -d --build` → `db Waiting` → `db Healthy` → `app Started`.
   `docker compose ps -a` → db `Up (healthy)`, app `Up`.
3. Browser: http://localhost:8080/books → `[]`.
   `python client.py` → `POST Dune: 201 …`, `POST without title: 400 …`, `GET /books: 200 [Dune]`.
4. `docker compose down`, `docker compose up -d` → /books: Dune is there.
5. `docker compose stop db` → http://localhost:8080/health → 503.
   `docker compose start db` → wait 2–3 s → /health → 200.
6. `docker compose down -v`, `docker compose up -d` → /books → `[]`.

After: `docker compose down -v`. (The L10 container `lib` does not exist any more: its books stay in an anonymous volume.)

## Render demo (slide 35), the same app
Before the lecture: Render → New → Web Service → a repo with this folder (Dockerfile listens on `${PORT:-5001}`), Free. Open the URL (Free sleeps after 15 min).
1. New → Postgres, Free, the same region → Create database.
2. Info → copy the Internal URL.
3. Web Service → Environment → `DATABASE_URL` = `postgresql+psycopg://` + the rest of the URL → Save and deploy.
4. `https://<app>.onrender.com/health` → 200; POST a book (httpx, the Render URL).
5. Manual Deploy → Deploy latest commit → /books: the book is there.
Not checked on Render (no access): the screens, the button names.
