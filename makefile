RUN_PYTHON=uv run

CR_HOST=ghcr.io
REPOSITORY=/
VERSION=latest

TAG=${CR_HOST}${REPOSITORY}:${VERSION}

compose:
	docker compose up --build -d

restart:
	docker compose restart $(SERVICES)

makemigrations:
	${RUN_PYTHON} python manage.py makemigrations

migrate:
	${RUN_PYTHON} python manage.py migrate

downgrade:
	${RUN_PYTHON} python manage.py downgrade

lint:
	${RUN_PYTHON} pre-commit run --all-files

collectstatic:
	${RUN_PYTHON} python manage.py collectstatic

createadmin:
	${RUN_PYTHON} python manage.py createsuperuser --username admin --email admin@admin.com
