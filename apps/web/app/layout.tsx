import "./globals.css";
export const metadata = { title: "AETHER — Brand Motion MVP", description: "Generate on-brand motion intros and social loops." };
export default function RootLayout({ children }: { children: React.ReactNode }){
  return <html lang="en"><body className="min-h-dvh">{children}</body></html>
}
