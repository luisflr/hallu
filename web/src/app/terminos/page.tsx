import type { Metadata } from "next";

import { Card } from "@/components/ui";

export const metadata: Metadata = { title: "Términos y condiciones" };

export default function Page() {
  return (
    <Card title="Términos y condiciones">
      <p className="text-slate-600">Versión 1.0. El texto legal está pendiente de redacción.</p>
    </Card>
  );
}
