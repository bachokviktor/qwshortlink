<p align="center"><img src="./frontend/public/logo.svg" height="256px" width="256px" alt="logo" /></p>

# QWShortLink

[![Unit tests](https://github.com/bachokviktor/qwshortlink/actions/workflows/tests.yml/badge.svg)](https://github.com/bachokviktor/qwshortlink/actions/workflows/tests.yml)

URL Shortener built with Django REST Framework and React

Shortened link of this repository: https://qwsl.click/l/sgGbnu

> [!CAUTION]
> Be cautious about which website you use.
>
> The only URL of the original QWShortLink is https://qwsl.click

## Features

- JWT Authentication with HttpOnly cookie
- Social Authentication (Google)
- REST API backend
- Swagger docs
- Caching with Redis
- Sending emails and periodic task scheduling with Celery
- Containerization with Docker
- Responsive React frontend
- Support of multiple languages

## Tech Stack

**Backend:** Django, Django REST Framework, dj-rest-auth, simplejwt, drf-spectacular, django-filter

**Frontend:** React, React Router, Axios

**Infrastructure:** PostgreSQL, Redis, Celery, nginx, Docker

**Testing and linting:** pytest, Ruff, mypy

## Quickstart

Clone the repository

``` bash
git clone https://github.com/bachokviktor/qwshortlink.git && cd qwshortlink
```

Set appropriate environmental variables in following files:

- `backend/.env`
- `frontend/.env`
- `db/.env`
- `redis/.env`

Add Redis configuration at `redis/redis.conf`

Build container images

``` bash
docker compose -f docker-compose.dev.yml build
```

Run the containers with Docker Compose

``` bash
docker compose -f docker-compose.dev.yml up
```

Create a superuser

``` bash
docker exec -it qwshortlink-backend python3 manage.py createsuperuser
```

## Testing

Currently, only unit tests for the backend are available

Run unit tests in Docker

``` bash
docker exec -t qwshortlink-backend pytest -v
```

Lint the backend with Ruff in Docker

``` bash
docker exec -t qwshortlink-backend ruff check
```

Format the backend with Ruff in Docker

``` bash
docker exec -t qwshortlink-backend ruff format
```

Type check the backend with mypy in Docker

``` bash
docker exec -t qwshortlink-backend mypy .
```

## Screenshots

![Dashboard](./screenshots/dashboard.png)

![Redirect Page](./screenshots/redirect.png)

## License

[MIT](https://choosealicense.com/licenses/mit/)
