# Pepeti Hemanth Kumar

**Software Engineer · Full-Stack & Backend**  
B.Tech in Computer Science & Engineering, [KL University](https://www.kluniversity.in/) (Class of 2028) · Vaddeswaram, Guntur, Andhra Pradesh, India

<p>
  <a href="https://www.linkedin.com/in/hemanth-kumar-0b9820330/" target="_blank" rel="noreferrer">
    <picture>
      <source media="(prefers-color-scheme: dark)" srcset="https://skillicons.dev/icons?i=linkedin&theme=dark" />
      <source media="(prefers-color-scheme: light)" srcset="https://skillicons.dev/icons?i=linkedin&theme=light" />
      <img src="https://skillicons.dev/icons?i=linkedin&theme=dark" alt="LinkedIn" width="44" height="44" />
    </picture>
  </a>&nbsp;
  <a href="mailto:pepetihemanthkumar@gmail.com">
    <picture>
      <source media="(prefers-color-scheme: dark)" srcset="https://skillicons.dev/icons?i=gmail&theme=dark" />
      <source media="(prefers-color-scheme: light)" srcset="https://skillicons.dev/icons?i=gmail&theme=light" />
      <img src="https://skillicons.dev/icons?i=gmail&theme=dark" alt="Gmail" width="44" height="44" />
    </picture>
  </a>&nbsp;
  <a href="https://github.com/pepetihemanthkumar-cyber" target="_blank" rel="noreferrer">
    <picture>
      <source media="(prefers-color-scheme: dark)" srcset="https://skillicons.dev/icons?i=github&theme=dark" />
      <source media="(prefers-color-scheme: light)" srcset="https://skillicons.dev/icons?i=github&theme=light" />
      <img src="https://skillicons.dev/icons?i=github&theme=dark" alt="GitHub" width="44" height="44" />
    </picture>
  </a>
</p>

![Open to Work](https://img.shields.io/badge/Status-Open_to_SWE_Internships_%26_Roles-238636?style=flat-square&logo=data%3Aimage%2Fsvg%2Bxml%3Bbase64%2CPHN2ZyB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIHZpZXdCb3g9IjAgMCAyNCAyNCIgZmlsbD0ibm9uZSIgc3Ryb2tlPSJ3aGl0ZSIgc3Ryb2tlLXdpZHRoPSIyLjIiIHN0cm9rZS1saW5lY2FwPSJyb3VuZCIgc3Ryb2tlLWxpbmVqb2luPSJyb3VuZCI%2BPHJlY3QgeD0iMiIgeT0iNyIgd2lkdGg9IjIwIiBoZWlnaHQ9IjE0IiByeD0iMiIgcnk9IjIiLz48cGF0aCBkPSJNMTYgMjFWNWEyIDIgMCAwIDAtMi0yaC00YTIgMiAwIDAgMC0yIDJ2MTYiLz48L3N2Zz4%3D)

<p>
  <a href="#at-a-glance">At a Glance</a> ·
  <a href="#selected-projects">Projects</a> ·
  <a href="#skills">Skills</a> ·
  <a href="#core-strengths">Strengths</a> ·
  <a href="#github-activity">Activity</a> ·
  <a href="#connect">Connect</a>
</p>

---

I build end-to-end software systems — distributed **Java / Spring Boot** services, **Next.js / React / TypeScript** web applications, **PostgreSQL** data models, and local-first desktop tools. I care about clean architecture, security by default, and shipping software backed by automated tests.

### At a Glance

| Project | Domain | Architecture | Standout Engineering Detail |
| :--- | :--- | :--- | :--- |
| **[BugPilot Studio](https://github.com/pepetihemanthkumar-cyber/BugPilot-Studio)** | Developer Tooling | Next.js 16 · Prisma · PostgreSQL | Signed GitHub webhooks + automated `bugpilot/fix-*` PR proposals |
| **[VAYRO](https://github.com/pepetihemanthkumar-cyber/VAYROFULL)** | Mobility & Fleet | Spring Cloud Microservices · React 19 | Interval overlap prevention `[start, end)` at repository level |
| **[NearShare](https://github.com/pepetihemanthkumar-cyber/airdrop)** | Desktop & Security | Tauri v2 · Rust · React 19 | ECDH P-256 + AES-256-GCM encryption · **820 automated tests** |
| **[SmartCity](https://github.com/pepetihemanthkumar-cyber/SmartCity)** | Civic Tech | Spring Boot 3.3 · React 18 · Leaflet | JWT + Google OAuth · interactive heatmaps & Dockerized API |

---

### Selected Projects

#### [BugPilot Studio](https://github.com/pepetihemanthkumar-cyber/BugPilot-Studio)
<a href="https://github.com/pepetihemanthkumar-cyber/BugPilot-Studio">
  <img src="./images/bugpilot-studio.jpg" alt="BugPilot Studio product preview" width="100%" />
</a>

Full-stack error intelligence, live API/URL testing, codebase scanning, and AI root-cause triage platform.
- **Stack:** Next.js 16 · TypeScript · Prisma · PostgreSQL · Docker
- **Highlights:** HTTP endpoint probing (`/dashboard/test-lab`), grouped issues & secret-redacted logs, P95 performance spans, session replay timelines, HMAC-signed GitHub webhooks (`X-Hub-Signature-256`), SDK key rotation, and automated `bugpilot/fix-*` pull requests.

<details>
<summary><strong>Engineering details &amp; key features</strong></summary>

- Diagnoses `sdk`, `llm`, and `github` API keys via `/api/v1/api-keys/diagnose` and supports safe SDK key rotation.
- Verifies inbound GitHub webhooks with `X-Hub-Signature-256` and signs outbound Slack/Discord/webhook alerts (`X-BugPilot-Signature`).
- Stages and approves `CodePatch` proposals before opening automated pull requests.
</details>

---

#### [VAYRO](https://github.com/pepetihemanthkumar-cyber/VAYROFULL)
<a href="https://github.com/pepetihemanthkumar-cyber/VAYROFULL">
  <img src="./images/vayro.jpg" alt="VAYRO fleet platform product preview" width="100%" />
</a>

Cloud-native microservices platform for vehicle rental and fleet lifecycle management.
- **Stack:** Java 21 · Spring Boot 3.4 · Spring Cloud · React 19 · PostgreSQL · Docker
- **Highlights:** Decoupled Auth, Catalogue, Reservation, and Notification services behind Spring Cloud API Gateway and Eureka; stateless HMAC-SHA256 JWT auth; interval overlap prevention (`[start, end)`) at the repository layer; async PDF invoice generation.

<details>
<summary><strong>Engineering details &amp; companion repositories</strong></summary>

- **Full Platform:** [`VAYROFULL`](https://github.com/pepetihemanthkumar-cyber/VAYROFULL) (Docker Compose local, staging, SSL & Supabase configs)
- **Standalone repos:** [`VAYROfrount`](https://github.com/pepetihemanthkumar-cyber/VAYROfrount) (frontend) · [`VAYROback`](https://github.com/pepetihemanthkumar-cyber/VAYROback) (backend)
- Enforces strict concurrency-safe booking intervals and stateless HMAC-SHA256 JWT validation across service boundaries.
</details>

---

#### [NearShare](https://github.com/pepetihemanthkumar-cyber/airdrop)
<a href="https://github.com/pepetihemanthkumar-cyber/airdrop">
  <img src="./images/nearshare.jpg" alt="NearShare desktop file transfer product preview" width="100%" />
</a>

Local-first, end-to-end encrypted file transfer application for desktop and web.
- **Stack:** Tauri v2 · Rust · React 19 · TypeScript · Vite
- **Highlights:** Zero-configuration LAN discovery, ECDH P-256 + AES-256-GCM authenticated streaming encryption, crash-safe resumable checkpoints, native system tray integration, and a deterministic test suite of **820 automated tests**.

<details>
<summary><strong>Engineering details &amp; verification</strong></summary>

- Combines a Rust/Tauri v2 native desktop shell with a React 19 web frontend.
- Implements durable transfer checkpoints so interrupted transfers resume cleanly without corruption.
- Ships with lint, type-check, security audit, and 820 deterministic unit/integration tests.
</details>

---

#### [SmartCity](https://github.com/pepetihemanthkumar-cyber/SmartCity) · [Backend](https://github.com/pepetihemanthkumar-cyber/smartcity-backend-)
<a href="https://github.com/pepetihemanthkumar-cyber/SmartCity">
  <img src="./images/smartcity.jpg" alt="SmartCity civic portal product preview" width="100%" />
</a>

Full-stack civic issue reporting and city services portal with a decoupled REST API.
- **Stack:** Java 17 · Spring Boot 3.3 · Spring Security · React 18 · Leaflet · PostgreSQL · Docker
- **Highlights:** Email/password and Google OAuth authentication with stateless JWT, role-based endpoints, full issue CRUD and status lifecycle, interactive Leaflet heatmaps, Recharts analytics, and Dockerized backend deployment.

<details>
<summary><strong>API overview</strong></summary>

- `/api/auth` — registration, login, Google OAuth verification, current user (`/me`)
- `/api/issues` — CRUD and status lifecycle (`PATCH /{id}/status`)
- `/city` — city records CRUD · `/api/upload` — file uploads · `/api/role` — admin/user access
</details>

<sub>*Project preview visuals illustrate the UI concepts and workflows; swap them anytime with live deployment screenshots.*</sub>

---

### <picture><source media="(prefers-color-scheme: dark)" srcset="./images/sparkle-dark.svg" /><source media="(prefers-color-scheme: light)" srcset="./images/sparkle-light.svg" /><img src="./images/sparkle-dark.svg" width="18" height="18" align="top" alt="" /></picture> Skills

#### <picture><source media="(prefers-color-scheme: dark)" srcset="./images/sparkle-dark.svg" /><source media="(prefers-color-scheme: light)" srcset="./images/sparkle-light.svg" /><img src="./images/sparkle-dark.svg" width="18" height="18" align="top" alt="" /></picture> Languages
<p>
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://skillicons.dev/icons?i=java,ts,js,rust,postgres,html,css&theme=dark" />
    <source media="(prefers-color-scheme: light)" srcset="https://skillicons.dev/icons?i=java,ts,js,rust,postgres,html,css&theme=light" />
    <img src="https://skillicons.dev/icons?i=java,ts,js,rust,postgres,html,css&theme=dark" alt="Languages" />
  </picture>
</p>

#### <picture><source media="(prefers-color-scheme: dark)" srcset="./images/sparkle-dark.svg" /><source media="(prefers-color-scheme: light)" srcset="./images/sparkle-light.svg" /><img src="./images/sparkle-dark.svg" width="18" height="18" align="top" alt="" /></picture> Frontend, Backend & Tools
<p>
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://skillicons.dev/icons?i=react,nextjs,vite,tauri,spring,prisma,docker,maven,git,githubactions&theme=dark" />
    <source media="(prefers-color-scheme: light)" srcset="https://skillicons.dev/icons?i=react,nextjs,vite,tauri,spring,prisma,docker,maven,git,githubactions&theme=light" />
    <img src="https://skillicons.dev/icons?i=react,nextjs,vite,tauri,spring,prisma,docker,maven,git,githubactions&theme=dark" alt="Frontend, Backend & Tools" />
  </picture>
</p>

| Category | Technologies |
| :--- | :--- |
| **Languages** | Java, TypeScript, JavaScript, Rust, SQL, HTML, CSS |
| **Frontend & Desktop** | React 19, Next.js 16, Vite, React Router, Tauri v2, Leaflet, Recharts |
| **Backend & Security** | Spring Boot 3, Spring Cloud (Eureka, API Gateway), Spring Security, Prisma, REST APIs, JWT, Google OAuth, HMAC Webhooks |
| **Data & Infrastructure** | PostgreSQL, Docker, Docker Compose, Maven, Git, GitHub Actions |

---

### Core Strengths

| Backend & Distributed Systems | Full-Stack & Product UI | Security & Engineering Quality |
| :--- | :--- | :--- |
| Microservices behind API Gateway & Eureka, concurrency-safe SQL modeling, REST API design, Dockerized services. | Type-safe Next.js & React SPAs, responsive dashboards, data visualization, and native desktop shells via Tauri. | Stateless JWT & OAuth flows, HMAC-signed webhooks, ECDH + AES-256-GCM encryption, env-based secrets, and automated testing. |

---

### GitHub Activity

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/pepetihemanthkumar-cyber/pepetihemanthkumar-cyber/output/stats-dark.svg" />
    <source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/pepetihemanthkumar-cyber/pepetihemanthkumar-cyber/output/stats-light.svg" />
    <img width="49%" src="https://raw.githubusercontent.com/pepetihemanthkumar-cyber/pepetihemanthkumar-cyber/output/stats-dark.svg" alt="GitHub Stats" />
  </picture>
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/pepetihemanthkumar-cyber/pepetihemanthkumar-cyber/output/top-langs-dark.svg" />
    <source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/pepetihemanthkumar-cyber/pepetihemanthkumar-cyber/output/top-langs-light.svg" />
    <img width="49%" src="https://raw.githubusercontent.com/pepetihemanthkumar-cyber/pepetihemanthkumar-cyber/output/top-langs-dark.svg" alt="Most Used Languages" />
  </picture>
</p>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/pepetihemanthkumar-cyber/pepetihemanthkumar-cyber/output/github-contribution-grid-snake-dark.svg" />
  <source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/pepetihemanthkumar-cyber/pepetihemanthkumar-cyber/output/github-contribution-grid-snake.svg" />
  <img alt="GitHub Contribution Graph" src="https://raw.githubusercontent.com/pepetihemanthkumar-cyber/pepetihemanthkumar-cyber/output/github-contribution-grid-snake-dark.svg" width="100%" />
</picture>

---

### <picture><source media="(prefers-color-scheme: dark)" srcset="./images/sparkle-dark.svg" /><source media="(prefers-color-scheme: light)" srcset="./images/sparkle-light.svg" /><img src="./images/sparkle-dark.svg" width="18" height="18" align="top" alt="" /></picture> Connect

I'm open to **Software Engineering**, **Full-Stack**, and **Backend Engineering** internships and opportunities, as well as collaborating on interesting open-source projects.

<p>
  <a href="https://www.linkedin.com/in/hemanth-kumar-0b9820330/" target="_blank" rel="noreferrer">
    <picture>
      <source media="(prefers-color-scheme: dark)" srcset="https://skillicons.dev/icons?i=linkedin&theme=dark" />
      <source media="(prefers-color-scheme: light)" srcset="https://skillicons.dev/icons?i=linkedin&theme=light" />
      <img src="https://skillicons.dev/icons?i=linkedin&theme=dark" alt="LinkedIn" width="48" height="48" />
    </picture>
  </a>&nbsp;&nbsp;
  <a href="mailto:pepetihemanthkumar@gmail.com">
    <picture>
      <source media="(prefers-color-scheme: dark)" srcset="https://skillicons.dev/icons?i=gmail&theme=dark" />
      <source media="(prefers-color-scheme: light)" srcset="https://skillicons.dev/icons?i=gmail&theme=light" />
      <img src="https://skillicons.dev/icons?i=gmail&theme=dark" alt="Gmail" width="48" height="48" />
    </picture>
  </a>&nbsp;&nbsp;
  <a href="https://github.com/pepetihemanthkumar-cyber" target="_blank" rel="noreferrer">
    <picture>
      <source media="(prefers-color-scheme: dark)" srcset="https://skillicons.dev/icons?i=github&theme=dark" />
      <source media="(prefers-color-scheme: light)" srcset="https://skillicons.dev/icons?i=github&theme=light" />
      <img src="https://skillicons.dev/icons?i=github&theme=dark" alt="GitHub" width="48" height="48" />
    </picture>
  </a>
</p>

- **LinkedIn:** [linkedin.com/in/hemanth-kumar-0b9820330](https://www.linkedin.com/in/hemanth-kumar-0b9820330/)
- **Email:** [pepetihemanthkumar@gmail.com](mailto:pepetihemanthkumar@gmail.com)
- **GitHub:** [github.com/pepetihemanthkumar-cyber](https://github.com/pepetihemanthkumar-cyber)
