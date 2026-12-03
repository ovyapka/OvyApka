/**
 * Tiny API client for the Django backend.
 * Keeps the access token in memory for now; swap for secure storage later.
 */

const API_URL = process.env.EXPO_PUBLIC_API_URL ?? "http://localhost:8000";

let accessToken: string | null = null;

export function setAccessToken(token: string | null) {
  accessToken = token;
}

async function request<T>(path: string, options: RequestInit = {}): Promise<T> {
  const headers: Record<string, string> = {
    "Content-Type": "application/json",
    ...(options.headers as Record<string, string>),
  };
  if (accessToken) {
    headers.Authorization = `Bearer ${accessToken}`;
  }

  const response = await fetch(`${API_URL}${path}`, { ...options, headers });
  if (!response.ok) {
    throw new Error(`API ${response.status}: ${await response.text()}`);
  }
  return (await response.json()) as T;
}

export const api = {
  async login(username: string, password: string) {
    const data = await request<{ access: string; refresh: string }>(
      "/api/auth/token/",
      { method: "POST", body: JSON.stringify({ username, password }) },
    );
    setAccessToken(data.access);
    return data;
  },

  getEvents: () => request<unknown[]>("/api/events/"),
  getGroups: () => request<unknown[]>("/api/groups/"),
  getMe: () => request<unknown>("/api/users/me/"),
};
