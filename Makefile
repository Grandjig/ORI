.PHONY: up down backend worker frontend seed logs install setup

up:
	docker compose up -d
	@sleep 5
	@docker compose ps

down:
	docker compose down

backend:
	cd backend && uv run uvicorn src.main:app --reload --host 0.0.0.0 --port 8000

worker:
	cd backend && uv run python -m arq src.worker.WorkerSettings

frontend:
	cd frontend && npm run dev

seed:
	cd backend && uv run python ../demo/seed.py

logs:
	docker compose logs -f neo4j qdrant postgres redis

install:
	cd backend && uv sync
	cd frontend && npm install || true

setup: up install seed
	@echo ""
	@echo "Ori is ready."
	@echo "Run 'make backend' in one terminal."
	@echo "Run 'make worker' in another terminal."
	@echo "Then test: /query What are our payment terms?"
