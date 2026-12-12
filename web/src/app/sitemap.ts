import type { MetadataRoute } from "next";

const BASE = "https://web-lyart-gamma-37.vercel.app";

export default function sitemap(): MetadataRoute.Sitemap {
  const routes = ["/", "/agents", "/rag", "/eval", "/guardrails"];
  return routes.map((route) => ({
    url: `${BASE}${route}`,
    lastModified: new Date(),
    changeFrequency: "weekly" as const,
    priority: route === "/" ? 1 : 0.8,
  }));
}
