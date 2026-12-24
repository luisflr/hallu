# Quickstart: Cuentas y acceso

1. `cp .env.example .env` y `docker compose up --build`.
2. Abre http://localhost:3000/registro y crea una cuenta.
3. Abre Mailpit en http://localhost:8025 y usa el enlace "Confirma tu correo".
4. Toca "Confirmar mi correo": entras y ves "Mi cuenta".
5. Cierra sesión y entra de nuevo en /ingresar.
6. Para Google, crea un ID de cliente OAuth con la URI de retorno `http://localhost:3000/accounts/google/login/callback/` y llena `GOOGLE_CLIENT_ID` y `GOOGLE_CLIENT_SECRET` en `.env`.
7. Pruebas del backend: `docker compose exec backend pytest`.
