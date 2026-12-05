# python-for-ai

Small Python scripts for learning the basics used in AI and data work: calling APIs, handling data with pandas, plotting with matplotlib and exporting files. Everything runs in Docker, with [uv](https://docs.astral.sh/uv/) managing dependencies, so you don't need a local Python or uv install.

## Requirements

- Docker with Docker Compose

## Setup

1. Create the environment files from the examples:

   ```sh
   cp .env.example .env
   cp src/.env.example src/.env
   ```

2. Build the image:

   ```sh
   docker compose build
   ```

3. Install the dependencies:

   ```sh
   docker compose run --rm app uv sync --locked
   ```

   Packages are installed into a virtual environment stored in a Docker volume, so they persist between runs. Run this again when `src/uv.lock` changes.

## Running scripts

```sh
docker compose run --rm app python main.py
docker compose run --rm -w /app/weather-test app python main.py
docker compose run --rm -w /app/sales-analysis app python analyzer.py
```

The `weather-test` and `sales-analysis` scripts use relative paths, so `-w` runs them from their own folder.

## Configuration

| File       | Variable               | Example         | Purpose                                 |
| ---------- | ---------------------- | --------------- | --------------------------------------- |
| `.env`     | `COMPOSE_PROJECT_NAME` | `python-for-ai` | Docker Compose project name             |
| `.env`     | `PYTHON_VERSION`       | `3.13`          | Python image version (required)         |
| `src/.env` | `APP_NAME`             | `python-for-ai` | Passed into the container's environment |

After changing `PYTHON_VERSION`, rebuild the image. The existing virtual environment volume still belongs to the old version, so remove the volumes and reinstall:

```sh
docker compose down --volumes
docker compose build
docker compose run --rm app uv sync --locked
```

The version must satisfy `requires-python` in `src/pyproject.toml` (currently `>=3.13`).

## Interactive shell

```sh
docker compose run --rm app bash
```

`src/` is mounted at `/app`, so edits on your machine apply immediately.

## Managing packages

| Task              | Command                                                                    |
| ----------------- | -------------------------------------------------------------------------- |
| Add a package     | `docker compose run --rm app uv add <package>`                             |
| Remove a package  | `docker compose run --rm app uv remove <package>`                          |
| Upgrade a package | `docker compose run --rm app sh -c "uv lock -P <package> && uv sync"`      |
| List packages     | `docker compose run --rm app uv tree`                                      |

Commit both `src/pyproject.toml` and `src/uv.lock` after any change.

## Project structure

```
.
├── _docker/python/Dockerfile
├── docker-compose.yml
├── .env.example
└── src/
    ├── main.py
    ├── pyproject.toml
    ├── uv.lock
    ├── .env.example
    ├── weather-test/
    │   ├── main.py
    │   ├── weather_api.py
    │   ├── data/
    │   └── output/
    └── sales-analysis/
        ├── analyzer.py
        ├── data/
        └── output/
```
