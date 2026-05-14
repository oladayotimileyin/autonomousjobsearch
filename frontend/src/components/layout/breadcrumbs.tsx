"use client";

import Link from "next/link";
import { usePathname } from "next/navigation";
import { ChevronRight, Home } from "lucide-react";
import { capitalize } from "@/lib/utils";

export function Breadcrumbs() {
  const pathname = usePathname();
  const segments = pathname.split("/").filter(Boolean);

  if (segments.length === 0) return null;

  const breadcrumbs = segments.map((segment, index) => {
    const href = "/" + segments.slice(0, index + 1).join("/");
    const label = capitalize(segment.replace(/-/g, " "));
    const isLast = index === segments.length - 1;
    return { href, label, isLast };
  });

  return (
    <nav className="hidden md:flex items-center gap-1 text-sm" aria-label="Breadcrumb">
      <Link href="/dashboard" className="text-gray-400 hover:text-gray-600">
        <Home className="h-4 w-4" />
      </Link>
      {breadcrumbs.map((crumb) => (
        <div key={crumb.href} className="flex items-center gap-1">
          <ChevronRight className="h-4 w-4 text-gray-300" />
          {crumb.isLast ? (
            <span className="font-medium text-gray-700">{crumb.label}</span>
          ) : (
            <Link href={crumb.href} className="text-gray-400 hover:text-gray-600">
              {crumb.label}
            </Link>
          )}
        </div>
      ))}
    </nav>
  );
}
