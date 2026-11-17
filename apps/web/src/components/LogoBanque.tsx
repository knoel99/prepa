import { libelleBanque } from "@/lib/banques";
import { imagesBanque, logoBanque, sigleDe } from "@/lib/logos";

/**
 * Logo d'une banque en `<img>` (jamais inline : le fichier vient d'un site
 * tiers), ou badge-sigle typographique si le registre n'en a pas.
 * `alt` = nom de la banque.
 */
export function LogoBanque({
  concours,
  taille = "moyen",
}: {
  concours: string;
  taille?: "petit" | "moyen";
}) {
  const nom = libelleBanque(concours);
  const logo = logoBanque(concours);
  const images = imagesBanque(concours);
  if (!logo?.fichier) {
    return (
      <span className={`logo-banque logo-banque--${taille} logo-banque--sigle`} role="img" aria-label={nom}>
        {sigleDe(concours)}
      </span>
    );
  }
  return (
    <span
      className={`logo-banque logo-banque--${taille} logo-banque--fond-${logo.fond}${images.length > 1 ? " logo-banque--ecoles" : ""}`}
      title={images.map((image) => image.nom ?? nom).join(" · ")}
    >
      {images.map((image) => (
        <span key={image.fichier} className="logo-banque__visuel">
          {/* eslint-disable-next-line @next/next/no-img-element -- fichier statique, pas d'optimiseur */}
          <img
            src={image.fichier!}
            alt={image.nom ?? nom}
            width={image.largeur}
            height={image.hauteur}
            loading="lazy"
            decoding="async"
            className="logo-banque__image"
          />
        </span>
      ))}
    </span>
  );
}
