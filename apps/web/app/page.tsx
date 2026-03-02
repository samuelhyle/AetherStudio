import Link from "next/link";
export default function Home(){
  return (
    <main className="mx-auto max-w-5xl px-6 py-20 text-center">
      <h1 className="text-5xl font-medium"><span className="gradient-text">AETHER</span></h1>
      <p className="mt-3 text-white/80">Turn logo + colors into animated intros and social packs.</p>
      <Link href="/studio" className="btn-primary mt-8 inline-block">Open Studio →</Link>
    </main>
  );
}
