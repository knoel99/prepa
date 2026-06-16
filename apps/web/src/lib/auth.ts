/** Lit le cookie csrftoken posé par Django (non HttpOnly). */
export function lireCsrf(): string {
  if (typeof document === "undefined") return "";
  const m = document.cookie.match(/(?:^|;\s*)csrftoken=([^;]+)/);
  return m ? decodeURIComponent(m[1]) : "";
}

export function headersCsrf(): HeadersInit {
  const token = lireCsrf();
  return token ? { "X-CSRFToken": token } : {};
}