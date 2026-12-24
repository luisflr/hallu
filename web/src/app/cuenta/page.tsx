import type { Metadata } from "next";

import { Account } from "./account";

export const metadata: Metadata = { title: "Mi cuenta" };

export default function AccountPage() {
  return <Account />;
}
