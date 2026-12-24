import type { NextConfig } from "next";

// La web y la API comparten origen: Next.js reenvía estas rutas al backend de Django,
// así la cookie de sesión y la de CSRF funcionan sin CORS.
const backendUrl = process.env.BACKEND_URL ?? "http://localhost:8000";

const nextConfig: NextConfig = {
  cacheComponents: true,
  // Django usa barra final en sus URLs; Next.js no debe quitarla.
  skipTrailingSlashRedirect: true,
  partialPrefetching: true,
  turbopack: {
    rules: {
      "*.css": {
        loaders: ["@tailwindcss/turbopack"],
        as: "*.css",
      },
    },
  },
  async rewrites() {
    // Cada prefijo va dos veces: con barra final (las URLs de Django) y sin ella (allauth).
    return ["api", "_allauth", "accounts"].flatMap((prefix) => [
      { source: `/${prefix}/:path*/`, destination: `${backendUrl}/${prefix}/:path*/` },
      { source: `/${prefix}/:path*`, destination: `${backendUrl}/${prefix}/:path*` },
    ]);
  },
};

export default nextConfig;
