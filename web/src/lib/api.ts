// Cliente mínimo para la API de Django y los endpoints de cuentas de allauth (modo headless).

const AUTH_BASE = "/_allauth/browser/v1";

export type ApiError = { message: string; code?: string; param?: string };

export type AuthResult = {
  status: number;
  ok: boolean;
  errors: ApiError[];
  pendingFlows: string[];
  isAuthenticated: boolean;
};

function readCookie(name: string): string | null {
  const match = document.cookie.match(new RegExp(`(?:^|; )${name}=([^;]*)`));
  return match ? decodeURIComponent(match[1]) : null;
}

export async function csrfToken(): Promise<string> {
  let token = readCookie("csrftoken");
  if (!token) {
    await fetch("/api/v1/csrf/", { credentials: "same-origin" });
    token = readCookie("csrftoken");
  }
  return token ?? "";
}

async function send(path: string, method: string, body?: unknown): Promise<Response> {
  return fetch(path, {
    method,
    credentials: "same-origin",
    headers: {
      "Content-Type": "application/json",
      "X-CSRFToken": await csrfToken(),
    },
    body: body === undefined ? undefined : JSON.stringify(body),
  });
}

async function toAuthResult(response: Response): Promise<AuthResult> {
  const json = await response.json().catch(() => ({}));
  const flows: { id: string; is_pending?: boolean }[] = json?.data?.flows ?? [];
  return {
    status: response.status,
    ok: response.ok,
    errors: json?.errors ?? [],
    pendingFlows: flows.filter((flow) => flow.is_pending).map((flow) => flow.id),
    isAuthenticated: Boolean(json?.meta?.is_authenticated),
  };
}

export type SignupInput = {
  name: string;
  email: string;
  phone?: string;
  password: string;
  accept_terms: boolean;
};

export const auth = {
  signup: async (input: SignupInput) => toAuthResult(await send(`${AUTH_BASE}/auth/signup`, "POST", input)),
  login: async (email: string, password: string) =>
    toAuthResult(await send(`${AUTH_BASE}/auth/login`, "POST", { email, password })),
  logout: async () => toAuthResult(await send(`${AUTH_BASE}/auth/session`, "DELETE")),
  verifyEmail: async (key: string) =>
    toAuthResult(await send(`${AUTH_BASE}/auth/email/verify`, "POST", { key })),
  requestPasswordReset: async (email: string) =>
    toAuthResult(await send(`${AUTH_BASE}/auth/password/request`, "POST", { email })),
  resetPassword: async (key: string, password: string) =>
    toAuthResult(await send(`${AUTH_BASE}/auth/password/reset`, "POST", { key, password })),
  /** Google: allauth necesita un POST de formulario normal que redirige al proveedor. */
  googleRedirect: async (callbackPath = "/cuenta") => {
    const form = document.createElement("form");
    form.method = "POST";
    form.action = `${AUTH_BASE}/auth/provider/redirect`;
    const fields: Record<string, string> = {
      provider: "google",
      process: "login",
      callback_url: `${window.location.origin}${callbackPath}`,
      csrfmiddlewaretoken: await csrfToken(),
    };
    for (const [name, value] of Object.entries(fields)) {
      const input = document.createElement("input");
      input.type = "hidden";
      input.name = name;
      input.value = value;
      form.appendChild(input);
    }
    document.body.appendChild(form);
    form.submit();
  },
};

export type Me = {
  id: number;
  email: string;
  name: string;
  phone: string;
  email_verified: boolean;
  terms_accepted: boolean;
};

export type Terms = { version: string; terms_url: string; privacy_url: string };

export const api = {
  me: async (): Promise<Me | null> => {
    const response = await fetch("/api/v1/me/", { credentials: "same-origin" });
    return response.ok ? response.json() : null;
  },
  currentTerms: async (): Promise<Terms | null> => {
    const response = await fetch("/api/v1/terms/current/");
    return response.ok ? response.json() : null;
  },
  acceptTerms: async (version: string) => (await send("/api/v1/me/terms/accept/", "POST", { version })).ok,
};

export function errorText(errors: ApiError[], fallback = "Algo salió mal. Intenta de nuevo."): string {
  return errors.length ? errors.map((error) => error.message).join(" ") : fallback;
}
