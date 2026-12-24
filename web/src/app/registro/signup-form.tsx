"use client";

import Link from "next/link";
import { useState } from "react";

import { Alert, Button, Card, Field, SecondaryButton } from "@/components/ui";
import { auth, errorText } from "@/lib/api";

export function SignupForm() {
  const [error, setError] = useState<string | null>(null);
  const [sentTo, setSentTo] = useState<string | null>(null);
  const [busy, setBusy] = useState(false);

  async function onSubmit(event: React.FormEvent<HTMLFormElement>) {
    event.preventDefault();
    const data = new FormData(event.currentTarget);
    setBusy(true);
    setError(null);
    const result = await auth.signup({
      name: String(data.get("name") ?? ""),
      email: String(data.get("email") ?? ""),
      phone: String(data.get("phone") ?? ""),
      password: String(data.get("password") ?? ""),
      accept_terms: data.get("accept_terms") === "on",
    });
    setBusy(false);
    if (result.pendingFlows.includes("verify_email") || result.ok) {
      setSentTo(String(data.get("email")));
    } else {
      setError(errorText(result.errors));
    }
  }

  if (sentTo) {
    return (
      <Card title="Revisa tu correo">
        <Alert tone="info">
          Te enviamos un enlace a {sentTo}. Ábrelo para confirmar tu cuenta.
        </Alert>
      </Card>
    );
  }

  return (
    <Card title="Crear cuenta">
      <SecondaryButton type="button" onClick={() => auth.googleRedirect()}>
        Continuar con Google
      </SecondaryButton>
      <form onSubmit={onSubmit} className="flex flex-col gap-4">
        <Field label="Nombre" name="name" required autoComplete="name" />
        <Field label="Correo" name="email" type="email" required autoComplete="email" />
        <Field label="Celular (opcional)" name="phone" type="tel" autoComplete="tel" />
        <Field label="Contraseña" name="password" type="password" required minLength={8} autoComplete="new-password" />
        <label className="flex items-start gap-2 text-sm text-slate-700">
          <input type="checkbox" name="accept_terms" required className="mt-1" />
          <span>
            Acepto los <Link href="/terminos" className="underline">términos</Link> y la{" "}
            <Link href="/privacidad" className="underline">política de privacidad</Link>.
          </span>
        </label>
        {error && <Alert>{error}</Alert>}
        <Button type="submit" disabled={busy}>
          {busy ? "Creando…" : "Crear cuenta"}
        </Button>
      </form>
      <p className="text-sm">
        ¿Ya tienes cuenta? <Link href="/ingresar" className="font-semibold text-emerald-700 underline">Ingresa</Link>
      </p>
    </Card>
  );
}
