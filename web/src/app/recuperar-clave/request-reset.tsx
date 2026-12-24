"use client";

import { useState } from "react";

import { Alert, Button, Card, Field } from "@/components/ui";
import { auth } from "@/lib/api";

export function RequestReset() {
  const [sent, setSent] = useState(false);

  async function onSubmit(event: React.FormEvent<HTMLFormElement>) {
    event.preventDefault();
    const data = new FormData(event.currentTarget);
    await auth.requestPasswordReset(String(data.get("email")));
    setSent(true); // Mismo mensaje exista o no la cuenta.
  }

  return (
    <Card title="Recuperar contraseña">
      {sent ? (
        <Alert tone="info">Si el correo tiene una cuenta, te enviamos un enlace para elegir una nueva contraseña.</Alert>
      ) : (
        <form onSubmit={onSubmit} className="flex flex-col gap-4">
          <Field label="Correo" name="email" type="email" required autoComplete="email" />
          <Button type="submit">Enviar enlace</Button>
        </form>
      )}
    </Card>
  );
}
