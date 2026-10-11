import { lireSessionPublique } from "@/lib/session";

import { BarreNavigation } from "./BarreNavigation";

export async function Barre() {
  const session = await lireSessionPublique();
  return <BarreNavigation connecte={session !== null} />;
}
