/// <reference types="vitest/config" />
import { defineConfig } from "vite";
import react from "@vitejs/plugin-react";
import tailwindcss from "@tailwindcss/vite";

// SITE_BASE is the folder the site is served from: "/" on Cloudflare Pages or a custom domain,
// "/<repository-name>/" on GitHub Pages (the deploy workflow sets it for you).
export default defineConfig({
  base: process.env.SITE_BASE ?? "/",
  plugins: [react(), tailwindcss()],
  test: { environment: "jsdom", setupFiles: ["./src/test-setup.ts"], globals: true },
});
