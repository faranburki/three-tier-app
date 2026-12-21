# Three-Tier Task Manager

DevOps and Cloud Computing lab - Faran Burki (FA23-BCS-057)

- **Frontend:** Nginx serving HTML/JS on port 80 (proxies `/api` to the backend)
- **Backend:** Node.js / Express REST API on port 5000
- **Database:** PostgreSQL 15

Run locally: `docker compose up -d --build`, then open http://localhost.

Tests: Selenium + pytest in `tests/`, run by the Jenkins pipeline in `Jenkinsfile`.
