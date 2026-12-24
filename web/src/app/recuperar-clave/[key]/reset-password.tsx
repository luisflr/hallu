"use client";

import Link from "next/link";
import { useParams } from "next/navigation";
import { useState } from "react";

import { Alert, Button, Card, Field } from "@/components/ui";
import { auth, errorText } from "@/lib/api";

export function ResetPassword() {
  const { key } = useParams<{ key: string }>();
  const [done, setDone] = useState(false);
  const [error, setError] = useState<string | null>(null);

  async function onSubmit(event: React.FormEvent<HTMLFormElement>) {
    event.preventDefault();
    const data = new FormData(event.currentTarget);
    const result = await auth.resetPassword(decodeURIComponent(key), String(data.get("password")));
    // allauth responde 401 cuando la clave cambió pero falta iniciar sesión.
    if (result.ok || result.status === 401) setDone(true);
    else setError(errorText(result.errors, "El enlace no es válido o ya venció."));
  }

  return (
    <Card title="Nueva contraseña">
      {done ? (
        <>
          <Alert tone="info">Tu contraseña cambió.</Alert>
          <Link href="/ingresar" className="font-semibold text-emerald-700 underline">Ingresar</Link>
        </>
      ) : (
        <form onSubmit={onSubmit} className="flex flex-col gap-4">
          <Field label="Nueva contraseña" name="password" type="password" required minLength={8} autoComplete="new-password" />
          {error && <Alert>{error}</Alert>}
          <Button type="submit">Guardar</Button>
        </form>
      )}
    </Card>
  );
}
