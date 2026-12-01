import react from "@vitejs/plugin-react";
import { resolve } from "node:path";
import { defineConfig } from "vite";
import config from "./SITE_CONFIG.json";

export default defineConfig({
  base: config.basePath,
  plugins: [react()],
  publicDir: "public",
  build: {
    outDir: "dist-pages",
    emptyOutDir: true,
    rollupOptions: { input: { index: resolve(__dirname, "index.html") } },
  },
});
