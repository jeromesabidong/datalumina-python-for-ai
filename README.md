# python-for-ai

Small Python scripts for learning the basics used in AI and data work: calling APIs, handling data with pandas, plotting with matplotlib and exporting files. Everything runs in Docker, so you don't need a local Python install.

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
   docker compose run --rm app pip install -r requirements.txt
   ```

   Packages are installed into a virtual environment stored in a Docker volume, so they persist between runs. Run this again when `src/requirements.txt` changes.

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
docker compose run --rm app pip install -r requirements.txt
```

## Interactive shell

```sh
docker compose run --rm app bash
```

`src/` is mounted at `/app`, so edits on your machine apply immediately.

## Adding a package

```sh
docker compose run --rm app sh -c "pip install <package> && pip freeze > requirements.txt"
```

## Project structure

```
.
├── _docker/python/Dockerfile
├── docker-compose.yml
├── .env.example
└── src/
    ├── main.py
    ├── requirements.txt
    ├── .env.example
    ├── weather-test/
    │   ├── weather_main.py
    │   └── data/
    └── sales-analysis/
        ├── analyzer.py
        ├── data/
        └── output/
```
