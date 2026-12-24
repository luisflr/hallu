import type { Metadata } from "next";

import { Card } from "@/components/ui";

export const metadata: Metadata = { title: "Política de privacidad" };

export default function Page() {
  return (
    <Card title="Política de privacidad">
      <p className="text-slate-600">Versión 1.0. El texto legal está pendiente de redacción.</p>
    </Card>
  );
}
