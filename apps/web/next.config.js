/** @type {import('next').NextConfig} */
const nextConfig = {
  reactStrictMode: true,
  env: {
    AETHER_API_URL: process.env.AETHER_API_URL || "http://localhost:8026"
  }
};
module.exports = nextConfig;
