"use client";

import Script from "next/script";
import { useRouter } from "next/navigation";
import { useEffect, useRef, useState } from "react";

import {
  preparerApple,
  terminerApple,
  terminerGoogle,
} from "@/app/compte/actions-fournisseurs";
import type { ConfigFournisseurs } from "@/lib/configCompte";
import { TEXTES_ERREUR } from "@/lib/messagesCompte";

declare global {
  interface Window {
    google?: {
      accounts: {
        id: {
          initialize: (config: {
            client_id: string;
            callback: (reponse: { credential?: string }) => void;
          }) => void;
          renderButton: (parent: HTMLElement, options: Record<string, string>) => void;
        };
      };
    };
    AppleID?: {
      auth: {
        init: (config: {
          clientId: string;
          scope: string;
          redirectURI: string;
          state: string;
          nonce: string;
          usePopup: boolean;
        }) => void;
      };
    };
  }
}

function Message({ texte }: { texte: string | null }) {
  if (!texte) return null;
  return (
    <p className="text-sm text-danger" role="alert">
      {texte}
    </p>
  );
}

function BoutonGoogle({ clientId }: { clientId: string }) {
  const ancre = useRef<HTMLDivElement>(null);
  const rendu = useRef(false);
  const routeur = useRouter();
  const [erreur, setErreur] = useState<string | null>(null);

  function afficher() {
    if (rendu.current || !ancre.current || !window.google) return;
    rendu.current = true;
    window.google.accounts.id.initialize({
      client_id: clientId,
      callback: (reponse) => {
        if (!reponse.credential) {
          setErreur(TEXTES_ERREUR.verification);
          return;
        }
        void terminerGoogle(reponse.credential).then((resultat) => {
          if ("erreur" in resultat) {
            setErreur(resultat.erreur);
            return;
          }
          routeur.refresh();
          routeur.push("/compte");
        });
      },
    });
    window.google.accounts.id.renderButton(ancre.current, {
      theme: "outline",
      size: "large",
      locale: "fr",
      text: "signin_with",
      shape: "rectangular",
    });
  }

  return (
    <div>
      <Script
        src="https://accounts.google.com/gsi/client?hl=fr"
        strategy="afterInteractive"
        onLoad={afficher}
      />
      <div ref={ancre} />
      <Message texte={erreur} />
    </div>
  );
}

type ReponseApple = {
  data?: { authorization?: { code?: string; state?: string } };
  authorization?: { code?: string; state?: string };
  error?: string;
};

function BoutonApple({ clientId, depuis }: { clientId: string; depuis: string }) {
  const routeur = useRouter();
  const prepare = useRef(false);
  const [erreur, setErreur] = useState<string | null>(null);

  useEffect(() => {
    const succes = (event: Event) => {
      const detail = (event as CustomEvent<ReponseApple>).detail;
      const authorization = detail?.data?.authorization ?? detail?.authorization;
      const code = authorization?.code;
      const state = authorization?.state;
      if (typeof code !== "string" || typeof state !== "string") {
        setErreur(TEXTES_ERREUR.verification);
        return;
      }
      void terminerApple({ code, state }).then((resultat) => {
        if ("erreur" in resultat) {
          setErreur(resultat.erreur);
          return;
        }
        routeur.refresh();
        routeur.push("/compte");
      });
    };
    const echec = (event: Event) => {
      const code = (event as CustomEvent<{ error?: string }>).detail?.error;
      setErreur(
        code === "user_cancelled_authorize" ? TEXTES_ERREUR.annulation : TEXTES_ERREUR.verification,
      );
    };
    document.addEventListener("AppleIDSignInOnSuccess", succes);
    document.addEventListener("AppleIDSignInOnFailure", echec);
    return () => {
      document.removeEventListener("AppleIDSignInOnSuccess", succes);
      document.removeEventListener("AppleIDSignInOnFailure", echec);
    };
  }, [routeur]);

  async function initialiser() {
    if (prepare.current || !window.AppleID) return;
    prepare.current = true;
    const prep = await preparerApple(depuis);
    if ("erreur" in prep) {
      setErreur(prep.erreur);
      return;
    }
    window.AppleID.auth.init({
      clientId,
      scope: "name email",
      redirectURI: prep.redirectUri,
      state: prep.state,
      nonce: prep.nonce,
      usePopup: true,
    });
  }

  return (
    <div>
      <Script
        src="https://appleid.cdn-apple.com/appleauth/static/jsapi/appleid/1/en_US/appleid.auth.js"
        strategy="afterInteractive"
        onLoad={() => void initialiser()}
      />
      <div
        id="appleid-signin"
        data-color="black"
        data-border="true"
        data-type="sign in"
      />
      <Message texte={erreur} />
    </div>
  );
}

function Demarrage({
  fournisseur,
  depuis,
  libelle,
}: {
  fournisseur: "github" | "openai";
  depuis: "connexion" | "inscription";
  libelle: string;
}) {
  return (
    <form action={`/compte/oauth/${fournisseur}`} method="get">
      <input type="hidden" name="depuis" value={depuis} />
      <button className="bouton bouton--large" type="submit">
        {libelle}
      </button>
    </form>
  );
}

export function BoutonsFournisseurs({
  config,
  depuis,
}: {
  config: ConfigFournisseurs;
  depuis: "connexion" | "inscription";
}) {
  if (!config.google && !config.apple && !config.github && !config.openai) return null;
  return (
    <section aria-label="Avec un fournisseur">
      <div className="fournisseurs">
        {config.google ? <BoutonGoogle clientId={config.google.clientId} /> : null}
        {config.apple ? <BoutonApple clientId={config.apple.clientId} depuis={depuis} /> : null}
        {config.github ? (
          <Demarrage fournisseur="github" depuis={depuis} libelle="GitHub" />
        ) : null}
        {config.openai ? (
          <Demarrage fournisseur="openai" depuis={depuis} libelle="Sign in with ChatGPT" />
        ) : null}
      </div>
      <p className="separateur" aria-hidden="true">
        ou
      </p>
    </section>
  );
}
