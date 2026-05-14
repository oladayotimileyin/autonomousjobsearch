import api from "./api";

export interface AuthUser {
  id: string;
  email: string;
  name: string;
  avatar_url?: string;
  role: string;
}

export interface LoginCredentials {
  email: string;
  password: string;
}

export interface RegisterData {
  name: string;
  email: string;
  password: string;
  role: string;
}

export interface AuthTokens {
  access_token: string;
  refresh_token: string;
  token_type: string;
}

const TOKEN_KEY = "auth_token";
const REFRESH_TOKEN_KEY = "refresh_token";

export function getStoredToken(): string | null {
  if (typeof window === "undefined") return null;
  return localStorage.getItem(TOKEN_KEY);
}

export function setStoredToken(token: string): void {
  if (typeof window === "undefined") return;
  localStorage.setItem(TOKEN_KEY, token);
  // Also set a cookie so the Next.js middleware can access the token
  // for server-side route protection. Uses SameSite=Lax for CSRF protection.
  // Add Secure flag when served over HTTPS to prevent token leakage on non-TLS connections.
  const secure = window.location.protocol === "https:" ? "; Secure" : "";
  document.cookie = `auth_token=${token}; path=/; max-age=${60 * 60 * 24 * 7}; SameSite=Lax${secure}`;
  api.setToken(token);
}

export function getStoredRefreshToken(): string | null {
  if (typeof window === "undefined") return null;
  return localStorage.getItem(REFRESH_TOKEN_KEY);
}

export function setStoredRefreshToken(token: string): void {
  if (typeof window === "undefined") return;
  localStorage.setItem(REFRESH_TOKEN_KEY, token);
}

export function clearAuthTokens(): void {
  if (typeof window === "undefined") return;
  localStorage.removeItem(TOKEN_KEY);
  localStorage.removeItem(REFRESH_TOKEN_KEY);
  // Clear the auth cookie as well
  document.cookie = "auth_token=; path=/; max-age=0; SameSite=Lax";
  api.setToken(null);
}

export function initializeAuth(): void {
  const token = getStoredToken();
  if (token) {
    api.setToken(token);
  }
}

export async function login(credentials: LoginCredentials): Promise<AuthTokens> {
  const tokens = await api.post<AuthTokens>("/api/v1/auth/login", credentials as unknown as Record<string, unknown>);
  setStoredToken(tokens.access_token);
  setStoredRefreshToken(tokens.refresh_token);
  return tokens;
}

export async function register(data: RegisterData): Promise<AuthTokens> {
  const tokens = await api.post<AuthTokens>("/api/v1/auth/register", data as unknown as Record<string, unknown>);
  setStoredToken(tokens.access_token);
  setStoredRefreshToken(tokens.refresh_token);
  return tokens;
}

export async function logout(): Promise<void> {
  try {
    await api.post("/api/v1/auth/logout");
  } finally {
    clearAuthTokens();
  }
}

export async function refreshToken(): Promise<AuthTokens | null> {
  const refresh = getStoredRefreshToken();
  if (!refresh) return null;

  try {
    const tokens = await api.post<AuthTokens>("/api/v1/auth/refresh", {
      refresh_token: refresh,
    });
    setStoredToken(tokens.access_token);
    setStoredRefreshToken(tokens.refresh_token);
    return tokens;
  } catch {
    clearAuthTokens();
    return null;
  }
}

export async function getCurrentUser(): Promise<AuthUser | null> {
  try {
    return await api.get<AuthUser>("/api/v1/users/me");
  } catch {
    return null;
  }
}
