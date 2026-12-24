"use client";

import { useRouter } from "next/navigation";
import { useEffect, useState } from "react";

import { Alert, Button, Card, SecondaryButton } from "@/components/ui";
import { api, auth, type Me, type Terms } from "@/lib/api";

export function Account() {
  const router = useRouter();
  const [me, setMe] = useState<Me | null | undefined>(undefined);
  const [terms, setTerms] = useState<Terms | null>(null);

  useEffect(() => {
    api.me().then((user) => {
      if (!user) {
        router.replace("/ingresar?next=/cuenta");
        return;
      }
      setMe(user);
      if (!user.terms_accepted) api.currentTerms().then(setTerms);
    });
  }, [router]);

  async function acceptTerms() {
    if (terms && (await api.acceptTerms(terms.version))) setMe(await api.me());
  }

  async function logout() {
    await auth.logout();
    router.push("/");
  }

  if (!me) return <Card title="Mi cuenta"><p>Cargando…</p></Card>;

  return (
    <Card title={`Hola, ${me.name}`}>
      <p className="text-slate-600">{me.email}</p>
      {!me.terms_accepted && terms && (
        <div className="flex flex-col gap-3">
          <Alert>
            Para seguir usando Hallu, acepta los{" "}
            <a href={terms.terms_url} className="underline">términos</a> y la{" "}
            <a href={terms.privacy_url} className="underline">política de privacidad</a> (versión {terms.version}).
          </Alert>
          <Button onClick={acceptTerms}>Aceptar</Button>
        </div>
      )}
      <SecondaryButton onClick={logout}>Cerrar sesión</SecondaryButton>
    </Card>
  );
}
