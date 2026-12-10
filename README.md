# Lunar Ranking Bot

Comando `/panel1 canal:#donde-quieras` que publica el panel de "¿Cómo se juega?".

## Local
1. `pip install -r requirements.txt`
2. Copia `.env.example` a `.env` y pon tu token.
3. Rellena los IDs de `CANALES` y `ROLES` en `bot.py`.
4. `python bot.py`

## Railway
1. Sube el repo a GitHub (sin el `.env`).
2. Railway > New Project > Deploy from GitHub repo.
3. En Variables añade `DISCORD_TOKEN` (y `GUILD_ID` si quieres).
4. Si no arranca solo, en Settings > Start Command: `python bot.py`.

## Invitar al bot
En el portal de desarrolladores > OAuth2 > scopes: `bot` y `applications.commands`.
Permisos: Ver canales, Enviar mensajes, Insertar enlaces.
