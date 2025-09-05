README.md: |
  # Flask + MySQL with Docker Compose

  Simple demo: Flask app connects to MySQL. Uses Docker Compose to create network and run services.

  ## Setup

  1. Copy `.env.example` to `.env` and edit values:
     ```
     cp .env.example .env
     ```

  2. Start:
     ```
     docker-compose up --build
     ```

  3. Open: http://localhost:5000

  4. Stop and remove containers (and volumes) if needed:
     ```
     docker-compose down
     ```

  ## Notes

  - On first run MySQL will initialize and run `db/init.sql`.
  - If you want to reset DB data: 
    ```
    docker-compose down -v
    ```
    (removes volumes).

