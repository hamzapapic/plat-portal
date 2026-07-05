# Platform Engineering Portal

Interni developer portal za automatizovano kreiranje mikroservisa sa GitHub repozitorijumima, CI/CD pipeline-ovima i katalogom servisa.

## Šta je ovo?

Platform Engineering Portal je interni developer portal izgrađen na [Backstage](https://backstage.io) frameworku (Spotify). Pruža centralizovano mesto za upravljanje softverskim komponentama, dokumentacijom i infrastrukturom unutar organizacije.

Portal rešava problem ručnog podešavanja novih projekata — kreiranja Dockerfile-a, CI/CD pipeline-ova, strukture foldera i registracije servisa. Umesto toga, sve to se uradi automatski kroz jedan wizard u browseru.

Trenutno su dostupna dva Software Template-a koja jednim klikom kreiraju spreman GitHub repozitorijum: **Node.js REST Service** i **Python FastAPI Service**. Svaki generisani repo sadrži kompletan kod, Dockerfile, GitHub Actions CI/CD pipeline, TechDocs dokumentaciju i `catalog-info.yaml` za automatsku registraciju u katalogu.

## Arhitektura

- **Backstage frontend** radi na portu `3000` (React aplikacija)
- **Backstage backend** radi na portu `7007` (Node.js)
- **GitHub API integracija** putem Personal Access Token-a — koristi se za kreiranje repozitorijuma i push inicijalnog koda
- **Dva Software Template-a:**
  - `Node.js REST Service` — Express.js mikroservis sa Dockerom i GitHub Actions CI/CD
  - `Python FastAPI Service` — FastAPI mikroservis sa auto-generisanim Swagger docs i GitHub Actions CI/CD
- Svaki generisani repo sadrži: izvorni kod, `Dockerfile`, GitHub Actions workflow, `catalog-info.yaml` i `docs/index.md` za TechDocs

## Preduslovi

- **Node.js 22+** — obavezno (isolated-vm zahteva v8::SourceLocation API koji postoji od v22)
- **Yarn 4**
- **Git**
- **Docker Desktop**
- **WSL2** na Windows-u (preporučeno)
- **GitHub Personal Access Token** sa scope-ovima: `repo`, `workflow`, `read:org`

## Pokretanje

1. Kloniraj repozitorijum:
   ```bash
   git clone <repo-url>
   cd plat-portal
   ```

2. Kopiraj `.env.example` u `.env` i postavi token:
   ```bash
   cp .env.example .env
   # Otvori .env i zameni ghp_your_token_here sa stvarnim tokenom
   ```

3. Instaliraj zavisnosti:
   ```bash
   yarn install --mode=skip-build
   ```

4. Exportuj environment varijable:
   ```bash
   export $(grep -v '^#' .env | xargs)
   ```

5. Pokreni portal:
   ```bash
   yarn start
   ```

6. Otvori [http://localhost:3000](http://localhost:3000)

## Korišćenje templatea

1. U levom meniju klikni na **Create**
2. Odaberi **Node.js REST Service** ili **Python FastAPI Service**
3. Popuni formu:
   - **Service Name** — ime servisa (samo mala slova i crtice, npr. `moj-servis`)
   - **Description** — kratak opis servisa
   - **Port** — port na kom servis sluša (podrazumevano 3000 ili 8000)
   - **GitHub repo location** — nalog i ime repozitorijuma na GitHub-u
4. Klikni **Create** — Backstage automatski:
   - Kreira GitHub repozitorijum
   - Push-uje inicijalni kod sa Dockerfile-om i CI/CD pipeline-om
   - Registruje servis u Software Catalog-u

## Generisani servisi

### Node.js REST Service

- Express.js aplikacija
- Endpoint-i: `GET /` (info o servisu) i `GET /health` (health check)
- Port konfigurabilan (podrazumevano `3000`)
- GitHub Actions: `test` job + `docker build` + smoke test

### Python FastAPI Service

- FastAPI aplikacija sa auto-generisanim Swagger docs na `/docs`
- Endpoint-i: `GET /` (info o servisu) i `GET /health` (health check)
- Port konfigurabilan (podrazumevano `8000`)
- GitHub Actions: `pytest` + `docker build` + smoke test

## Struktura projekta

```
plat-portal/
├── app-config.yaml
├── docker-compose.yml
├── Dockerfile.backstage
├── .env.example
├── catalog/
│   └── templates/
│       ├── node-service/
│       │   ├── template.yaml
│       │   └── skeleton/
│       └── fastapi-service/
│           ├── template.yaml
│           └── skeleton/
└── packages/
    ├── app/        (React frontend, port 3000)
    └── backend/    (Node.js backend, port 7007)
```

## Tehnologije

| Tehnologija | Uloga |
|---|---|
| [Backstage (Spotify)](https://backstage.io) | Internal developer portal framework |
| Node.js 22 + Yarn 4 | Runtime i package manager |
| GitHub API | Kreiranje repozitorijuma i upravljanje kodom |
| Docker + Docker Compose | Kontejnerizacija aplikacije |
| GitHub Actions | CI/CD pipeline u generisanim repo-ima |
