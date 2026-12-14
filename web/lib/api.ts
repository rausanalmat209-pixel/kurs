import { getValidToken } from "./auth";

export class ApiError extends Error {
  readonly status: number;
  readonly detail: string;

  constructor(status: number, detail: string) {
    super(`HTTP ${status}: ${detail}`);
    this.name = "ApiError";
    this.status = status;
    this.detail = detail;
  }
}

async function extractErrorDetail(res: Response): Promise<string> {
  const fallback = res.statusText || `Request failed with status ${res.status}`;
  const text = await res.text();
  if (!text) {
    return fallback;
  }

  try {
    const data = JSON.parse(text) as { detail?: unknown };
    if (typeof data.detail === "string") {
      return data.detail;
    }
    if (data.detail !== undefined) {
      return JSON.stringify(data.detail);
    }
    return text;
  } catch {
    return text;
  }
}

/**
 * Unified API request helper:
 * - Accepts relative /api/... paths only
 * - Refreshes in-memory Bearer token via updateToken(30) before each request
 * - Sends/parses JSON and throws ApiError(status, detail) when !res.ok
 */
export async function request<T = unknown>(
  path: string,
  options: RequestInit = {},
): Promise<T> {
  if (!path.startsWith("/api/")) {
    throw new Error(`API path must be relative and start with /api/: ${path}`);
  }

  const token = await getValidToken();
  const headers = new Headers(options.headers);

  if (!headers.has("Accept")) {
    headers.set("Accept", "application/json");
  }

  if (options.body && !(options.body instanceof FormData) && !headers.has("Content-Type")) {
    headers.set("Content-Type", "application/json");
  }

  if (token) {
    headers.set("Authorization", `Bearer ${token}`);
  }

  const res = await fetch(path, {
    ...options,
    headers,
  });

  if (!res.ok) {
    const detail = await extractErrorDetail(res);
    throw new ApiError(res.status, detail);
  }

  if (res.status === 204) {
    return undefined as T;
  }

  const text = await res.text();
  if (!text) {
    return undefined as T;
  }

  return JSON.parse(text) as T;
}
