# Session 10: package the app so it runs the same on any machine.
# Stage 1 builds the React interface; stage 2 is the Python API that serves it. Node never ships in the final image.
FROM node:26-slim AS web
WORKDIR /web
COPY web/package.json web/package-lock.json ./
RUN npm ci --no-audit --no-fund
COPY web/ ./
RUN npm run build

FROM python:3.13-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY . .
COPY --from=web /web/dist ./web/dist

# Never bake secrets into the image: pass them at run time (docker compose reads .env).
ENV HOST=0.0.0.0 PORT=8000
EXPOSE 8000
CMD ["python", "-m", "app.api"]
