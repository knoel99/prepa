# braces — GHSA-vfj7-8cjw-p6xm (alerte Dependabot #39)

Constat au 2026-10-06 : **aucun correctif publié**. Le lockfile n'est pas modifié.

`apps/web/package-lock.json` ne contient qu'une copie, en dépendance de développement :

`eslint-config-next@16.2.9` → `@next/eslint-plugin-next@16.2.9` → `fast-glob@3.3.1` → `micromatch@4.0.8` → `braces@3.0.3` (`dev: true`).

Pas de `chokidar`. Le site de consultation n'appelle pas `braces`.

## Registre et advisory

- `npm view braces version` → `3.0.3` ; `dist-tags.latest` → `3.0.3`. Dernière publication : 2024-05-21. Aucune `3.0.4`.
- [GHSA-vfj7-8cjw-p6xm](https://github.com/advisories/GHSA-vfj7-8cjw-p6xm) / CVE-2026-93687, sévérité haute, mis à jour le 2026-10-02 : plage `<= 3.0.3`, `first_patched_version` = `null`.
- [micromatch/braces](https://github.com/micromatch/braces) : dernier tag `3.0.3`, aucune release. Les PR de garde de profondeur (#72, #75) sont fermées sans merge ; #77, #78 et #79 sont ouvertes.

Les pages tierces qui annoncent un correctif en 3.0.4 ne correspondent pas au registre npm.

## Suite

Laisser l'alerte ouverte et surveiller le registre ainsi que `first_patched_version`. Ne pas poser d'`overrides` vers un fork ou une PR non publiée.
