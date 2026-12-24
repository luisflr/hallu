# Hallu · web

Next.js (App Router, TypeScript, Tailwind). Las rutas `/api`, `/_allauth` y `/accounts` se reenvían al backend de Django (variable `BACKEND_URL`), así la web y la API comparten origen y cookies.

```bash
npm install
BACKEND_URL=http://localhost:8000 npm run dev
```
