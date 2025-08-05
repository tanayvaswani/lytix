# Lytix

The analytics API built using FastAPI and Tigerdata.

## Setup

### Using Docker

1. Build the docker image: `docker build -t lytix-api -f Dockerfile`
2. Run the docker container: `docker run lytix-api`

### Using Docker Compose

1. To run the app with hot reloading: `docker compose up --watch`
2. To stop all the services: `docker compose down -v`
3. To have access to the shell: `docker compose run lytix-api /bin/bash`
