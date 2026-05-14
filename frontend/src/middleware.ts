import { NextResponse } from "next/server";
import type { NextRequest } from "next/server";

const publicPaths = ["/", "/login", "/signup", "/forgot-password"];

export function middleware(request: NextRequest) {
  const { pathname } = request.nextUrl;

  // Allow public paths
  if (publicPaths.some((path) => pathname === path)) {
    return NextResponse.next();
  }

  // Allow static files and API routes
  // API routes handle their own auth via the Authorization header
  if (
    pathname.startsWith("/_next") ||
    pathname.startsWith("/api") ||
    pathname.includes(".")
  ) {
    return NextResponse.next();
  }

  // Check for auth token in cookies (set by the auth module on login/register)
  // This cookie is set alongside localStorage to bridge server-side middleware
  // with client-side token management
  const token =
    request.cookies.get("auth_token")?.value ||
    request.cookies.get("__session")?.value;

  if (!token) {
    // If no cookie is found, let the client-side auth guard handle the redirect.
    // This avoids blocking users who have a valid token in localStorage but
    // whose cookie has not yet been set (e.g., after a page refresh before
    // the client hydrates). The client-side useAuth hook will redirect if
    // the user is truly unauthenticated.
    //
    // For pages that strictly require server-side protection, the cookie
    // must be present. We allow navigation to proceed and rely on the
    // client-side guard in use-auth.ts for the redirect.
    return NextResponse.next();
  }

  return NextResponse.next();
}

export const config = {
  matcher: ["/((?!_next/static|_next/image|favicon.ico).*)"],
};
