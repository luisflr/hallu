"use client";

import Link from "next/link";
import { useParams } from "next/navigation";
import { useState } from "react";

import { Alert, Button, Card } from "@/components/ui";
import { auth, errorText } from "@/lib/api";

export function VerifyEmail() {
  const { key } = useParams<{ key: string }>();
  const [state, setState] = useState<"idle" | "busy" | "done" | "error">("idle");
  const [error, setError] = useState("");

  // La confirmación es un POST explícito: algunos lectores de correo abren los enlaces solos.
  async function confirm() {
    setState("busy");
    const result = await auth.verifyEmail(decodeURIComponent(key));
    if (result.ok) {
      setState("done");
    } else {
      setError(errorText(result.errors, "El enlace no es válido o ya venció."));
      setState("error");
    }
  }

  return (
    <Card title="Confirmar correo">
      {state === "done" ? (
        <>
          <Alert tone="info">Tu correo quedó confirmado.</Alert>
          <Link href="/cuenta" className="font-semibold text-emerald-700 underline">Ir a mi cuenta</Link>
        </>
      ) : (
        <>
          {state === "error" && <Alert>{error}</Alert>}
          <Button onClick={confirm} disabled={state === "busy"}>
            {state === "busy" ? "Confirmando…" : "Confirmar mi correo"}
          </Button>
        </>
      )}
    </Card>
  );
}
