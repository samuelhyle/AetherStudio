import type { Config } from "tailwindcss";
const config: Config = {
  content: ["./app/**/*.{ts,tsx}", "./components/**/*.{ts,tsx}"],
  theme: { extend: {
    colors: { cosmic: { bg: "#050507", text: "#F9FAFB" } },
    borderRadius: { '3xl': '1.5rem' }
  }},
  plugins: [],
};
export default config;
