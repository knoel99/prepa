import { redirect } from "next/navigation";

/** La méthode vit désormais sur l'accueil, section « Comment un corrigé est rédigé ». */
export default function Methode() {
  redirect("/#methode");
}
