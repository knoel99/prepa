"use client";

import { useState } from "react";

import type { ChoixTheme } from "@/lib/theme";

import { SelecteurTheme, useChoixThemePartage } from "./SelecteurTheme";

/** Sélecteur de thème du pied de page, synchronisé avec celui du menu téléphone. */
export function ThemePied({ theme }: { theme: ChoixTheme }) {
  const [choix, setChoix] = useState<ChoixTheme>(theme);
  useChoixThemePartage(setChoix);
  return <SelecteurTheme choix={choix} onChoix={setChoix} className="selecteur-theme--compact pied__theme" />;
}
