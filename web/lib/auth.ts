import Keycloak, { type KeycloakServerConfig } from "keycloak-js";

interface AuthConfigResponse {
  url: string;
  realm: string;
  clientId?: string;
  client_id?: string;
}

let keycloakInstance: Keycloak | null = null;
let initPromise: Promise<boolean> | null = null;

function resolveServerConfig(raw: AuthConfigResponse): KeycloakServerConfig {
  const clientId = raw.clientId ?? raw.client_id;
  if (!raw.url || !raw.realm || !clientId) {
    throw new Error("Invalid auth configuration received from /api/auth/config");
  }
  return {
    url: raw.url,
    realm: raw.realm,
    clientId,
  };
}

/**
 * Initializes Keycloak client in browser memory using dynamic config from GET /api/auth/config.
 * Tokens are kept strictly in memory (never in localStorage or sessionStorage).
 */
export async function initAuth(): Promise<boolean> {
  if (typeof window === "undefined") {
    return false;
  }

  if (keycloakInstance?.didInitialize) {
    return Boolean(keycloakInstance.authenticated);
  }

  if (initPromise) {
    return initPromise;
  }

  initPromise = (async () => {
    const res = await fetch("/api/auth/config", { cache: "no-store" });
    if (!res.ok) {
      throw new Error(`Failed to load auth config (HTTP ${res.status})`);
    }

    const rawConfig = (await res.json()) as AuthConfigResponse;
    const config = resolveServerConfig(rawConfig);

    const kc = new Keycloak(config);
    const authenticated = await kc.init({
      onLoad: "check-sso",
      pkceMethod: "S256",
      checkLoginIframe: false,
    });

    keycloakInstance = kc;
    return authenticated;
  })().catch((err) => {
    initPromise = null;
    throw err;
  });

  return initPromise;
}

/**
 * Refreshes the access token if it expires within 30 seconds and returns it from memory.
 */
export async function getValidToken(): Promise<string | null> {
  if (typeof window === "undefined") {
    return null;
  }

  if (!keycloakInstance) {
    return null;
  }

  if (!keycloakInstance.authenticated) {
    return null;
  }

  try {
    await keycloakInstance.updateToken(30);
    return keycloakInstance.token ?? null;
  } catch {
    await keycloakInstance.clearToken();
    return null;
  }
}

export function getToken(): string | null {
  return keycloakInstance?.token ?? null;
}

export function isAuthenticated(): boolean {
  return Boolean(keycloakInstance?.authenticated && keycloakInstance.token);
}

export async function login(): Promise<void> {
  await initAuth();
  if (!keycloakInstance) {
    throw new Error("Keycloak client is not initialized");
  }
  await keycloakInstance.login();
}

export async function logout(): Promise<void> {
  if (!keycloakInstance) {
    return;
  }
  await keycloakInstance.logout();
}
