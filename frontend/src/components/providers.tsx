"use client";

import { createContext, useContext, useState, useEffect, type ReactNode } from "react";
import { useToast, type Toast } from "@/hooks/use-toast";
import { ToastContainer } from "@/components/ui/toast";
import { initializeAuth } from "@/lib/auth";

interface ToastContextValue {
  toasts: Toast[];
  addToast: (toast: Omit<Toast, "id">) => void;
  removeToast: (id: string) => void;
  clearToasts: () => void;
}

const ToastContext = createContext<ToastContextValue>({
  toasts: [],
  addToast: () => {},
  removeToast: () => {},
  clearToasts: () => {},
});

export function useToastContext() {
  return useContext(ToastContext);
}

interface ProvidersProps {
  children: ReactNode;
}

export function Providers({ children }: ProvidersProps) {
  const { toasts, addToast, removeToast, clearToasts } = useToast();
  const [mounted, setMounted] = useState(false);

  useEffect(() => {
    setMounted(true);
    initializeAuth();
  }, []);

  if (!mounted) {
    return <>{children}</>;
  }

  return (
    <ToastContext.Provider value={{ toasts, addToast, removeToast, clearToasts }}>
      {children}
      <ToastContainer toasts={toasts} onClose={removeToast} />
    </ToastContext.Provider>
  );
}
