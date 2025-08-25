# 🔐 Pass Manager

A **self-hosted password & secret manager** for teams.  
Built with **FastAPI + Postgres**, with secrets encrypted at rest using **AES-256-GCM**.  
No external Vault or Keycloak dependency – everything runs in one stack with Docker.

---

## ✨ Features (MVP)

- **User accounts** with password hashing (bcrypt) + JWT authentication  
- **Teams & roles**: `owner / writer / reader`  
- **Secrets encrypted at rest** in Postgres (envelope encryption with a master key)  
- **REST API** for creating, reading, and updating secrets  
- **Dockerized**: one command to run  

Planned:
- [ ] Per-secret sharing with users outside a team  
- [ ] Audit log of secret access  
- [ ] Key rotation  
- [ ] Optional SSO (OIDC/Keycloak)  
- [ ] Web UI (React/Next.js)

---

## 🛠️ Tech Stack

- [FastAPI](https://fastapi.tiangolo.com/) → backend API framework  
- [Postgres](https://www.postgresql.org/) → database for metadata + encrypted secrets  
- [cryptography](https://cryptography.io/) → AES-GCM envelope encryption  
- [Docker Compose](https://docs.docker.com/compose/) → orchestrates services  

> Why this stack?  
> - Python + FastAPI: minimal, clean, async-ready.  
> - Postgres: proven, supports structured data & JSON.  
> - Cryptography: industry-standard AES-GCM.  
> - Docker: reproducible dev environment, easy to share.  

---

## 🚀 Getting Started

### 1. Clone repo
```bash
git clone https://github.com/<your-username>/pass_manager.git
cd pass_manager
