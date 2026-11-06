import { lireSessionPublique } from "@/lib/session";
import type { ChoixTheme } from "@/lib/theme";

import { BarreNavigation } from "./BarreNavigation";

export async function Barre({ theme }: { theme: ChoixTheme }) {
  const session = await lireSessionPublique();
  return <BarreNavigation connecte={session !== null} theme={theme} />;
}
