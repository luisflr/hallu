"use client";

import Link from "next/link";
import { useRouter, useSearchParams } from "next/navigation";
import { useState } from "react";

import { Alert, Button, Card, Field, SecondaryButton } from "@/components/ui";
import { auth, errorText } from "@/lib/api";

export function LoginForm() {
  const router = useRouter();
  const params = useSearchParams();
  const next = params.get("next") ?? "/cuenta";
  const googleFailed = params.get("error") === "google";
  const [error, setError] = useState<string | null>(googleFailed ? "No se pudo ingresar con Google." : null);
  const [busy, setBusy] = useState(false);

  async function onSubmit(event: React.FormEvent<HTMLFormElement>) {
    event.preventDefault();
    const data = new FormData(event.currentTarget);
    setBusy(true);
    setError(null);
    const result = await auth.login(String(data.get("email")), String(data.get("password")));
    setBusy(false);
    if (result.ok) {
      router.push(next.startsWith("/") ? next : "/cuenta");
    } else if (result.pendingFlows.includes("verify_email")) {
      setError("Confirma tu correo con el enlace que te enviamos antes de ingresar.");
    } else {
      setError(errorText(result.errors, "Correo o contraseña incorrectos."));
    }
  }

  return (
    <Card title="Ingresar">
      <SecondaryButton type="button" onClick={() => auth.googleRedirect(next)}>
        Continuar con Google
      </SecondaryButton>
      <form onSubmit={onSubmit} className="flex flex-col gap-4">
        <Field label="Correo" name="email" type="email" required autoComplete="email" />
        <Field label="Contraseña" name="password" type="password" required autoComplete="current-password" />
        {error && <Alert>{error}</Alert>}
        <Button type="submit" disabled={busy}>
          {busy ? "Ingresando…" : "Ingresar"}
        </Button>
      </form>
      <div className="flex justify-between text-sm">
        <Link href="/recuperar-clave" className="underline">¿Olvidaste tu contraseña?</Link>
        <Link href="/registro" className="font-semibold text-emerald-700 underline">Crear cuenta</Link>
      </div>
    </Card>
  );
}
