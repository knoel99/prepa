/**
 * Mode développement : construit `dist/` (~1 s) puis lance `dist/server.mjs`
 * en relayant les arguments CLI (`-p`, `--port`, `-H`, `--hostname`) et les signaux.
 */
import { execFileSync, spawn } from "node:child_process";
import path from "node:path";
import { fileURLToPath } from "node:url";

const RACINE = path.resolve(path.dirname(fileURLToPath(import.meta.url)), "..");

execFileSync(
  process.execPath,
  [
    "--experimental-strip-types",
    "--disable-warning=ExperimentalWarning",
    "--disable-warning=MODULE_TYPELESS_PACKAGE_JSON",
    path.join(RACINE, "scripts/build.mjs"),
  ],
  { cwd: RACINE, stdio: "inherit" },
);

const enfant = spawn(process.execPath, [path.join(RACINE, "dist/server.mjs"), ...process.argv.slice(2)], {
  cwd: RACINE,
  stdio: "inherit",
});

for (const signal of ["SIGINT", "SIGTERM"]) {
  process.on(signal, () => {
    enfant.kill(signal);
  });
}

enfant.on("exit", (code) => {
  process.exit(code ?? 0);
});
