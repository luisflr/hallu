import type { Metadata } from "next";

import { RequestReset } from "./request-reset";

export const metadata: Metadata = { title: "Recuperar contraseña" };

export default function RequestResetPage() {
  return <RequestReset />;
}
