"use client";

import { useState, useEffect, useCallback } from "react";
import { useRouter } from "next/navigation";
import {
  type AuthUser,
  type LoginCredentials,
  type RegisterData,
  login as loginApi,
  register as registerApi,
  logout as logoutApi,
  getCurrentUser,
  initializeAuth,
} from "@/lib/auth";

interface UseAuthReturn {
  user: AuthUser | null;
  loading: boolean;
  isAuthenticated: boolean;
  login: (credentials: LoginCredentials) => Promise<void>;
  register: (data: RegisterData) => Promise<void>;
  logout: () => Promise<void>;
  refresh: () => Promise<void>;
}

export function useAuth(): UseAuthReturn {
  const [user, setUser] = useState<AuthUser | null>(null);
  const [loading, setLoading] = useState(true);
  const router = useRouter();

  useEffect(() => {
    initializeAuth();
    loadUser();
  }, []);

  const loadUser = async () => {
    try {
      const currentUser = await getCurrentUser();
      setUser(currentUser);
    } catch {
      setUser(null);
    } finally {
      setLoading(false);
    }
  };

  const login = useCallback(
    async (credentials: LoginCredentials) => {
      await loginApi(credentials);
      await loadUser();
      router.push("/dashboard");
    },
    [router]
  );

  const register = useCallback(
    async (data: RegisterData) => {
      await registerApi(data);
      await loadUser();
      router.push("/dashboard");
    },
    [router]
  );

  const logout = useCallback(async () => {
    await logoutApi();
    setUser(null);
    router.push("/login");
  }, [router]);

  const refresh = useCallback(async () => {
    await loadUser();
  }, []);

  return {
    user,
    loading,
    isAuthenticated: !!user,
    login,
    register,
    logout,
    refresh,
  };
}
