'use client';
import { useEffect, useRef, useState } from 'react';
import lottie from 'lottie-web';

type Brand = { name:string; primary:string; secondary:string; accent:string; bg:string };

export default function Studio(){
  const api = process.env.AETHER_API_URL as string;
  const [brand, setBrand] = useState<Brand>({ name:'Astro Labs', primary:'#8B5CF6', secondary:'#3A86FF', accent:'#FF5EA2', bg:'#050507' });
  const [logoB64, setLogoB64] = useState<string | null>(null);
  const [poster, setPoster] = useState<string | null>(null);
  const [lottieData, setLottieData] = useState<any>(null);
  const containerRef = useRef<HTMLDivElement|null>(null);
  const animRef = useRef<any>(null);

  useEffect(()=>{
    if(containerRef.current && lottieData){
      if(animRef.current){ animRef.current.destroy(); }
      animRef.current = lottie.loadAnimation({
        container: containerRef.current,
        renderer: 'svg',
        loop: true,
        autoplay: true,
        animationData: lottieData
      });
    }
    return ()=>{ animRef.current?.destroy?.(); };
  }, [lottieData]);

  function handleLogo(e:any){
    const file = e.target.files?.[0];
    if(!file) return;
    const reader = new FileReader();
    reader.onload = ()=>{
      const b64 = (reader.result as string).split(',')[1];
      setLogoB64(b64);
    };
    reader.readAsDataURL(file);
  }

  async function generate(){
    const res = await fetch(`${api}/brand/preview`,{
      method:'POST', headers:{'Content-Type':'application/json'},
      body: JSON.stringify({ brand, logo_png_b64: logoB64 })
    });
    const data = await res.json();
    if(data.poster_png_b64){ setPoster(`data:image/png;base64,${data.poster_png_b64}`); }
    if(data.lottie_json){ setLottieData(data.lottie_json); }
  }

  function downloadLottie(){
    if(!lottieData) return;
    const a = document.createElement('a');
    a.href = URL.createObjectURL(new Blob([JSON.stringify(lottieData, null, 2)], { type: 'application/json' }));
    a.download = `aether_${brand.name.replace(/\s+/g,'_').toLowerCase()}.json`;
    a.click();
  }

  return (
    <main className="px-6 py-10">
      <div className="mx-auto grid max-w-6xl grid-cols-1 gap-6 md:grid-cols-3">
        <aside className="card p-6 space-y-3">
          <div className="text-xl font-medium">Brand</div>
          <input className="input" placeholder="Brand Name" value={brand.name} onChange={(e)=>setBrand({...brand, name:e.target.value})}/>
          <div className="grid grid-cols-2 gap-2">
            <div><div className="text-xs text-white/70 mb-1">Primary</div><input type="color" className="w-full h-10 rounded" value={brand.primary} onChange={(e)=>setBrand({...brand, primary:e.target.value})}/></div>
            <div><div className="text-xs text-white/70 mb-1">Secondary</div><input type="color" className="w-full h-10 rounded" value={brand.secondary} onChange={(e)=>setBrand({...brand, secondary:e.target.value})}/></div>
            <div><div className="text-xs text-white/70 mb-1">Accent</div><input type="color" className="w-full h-10 rounded" value={brand.accent} onChange={(e)=>setBrand({...brand, accent:e.target.value})}/></div>
            <div><div className="text-xs text-white/70 mb-1">Background</div><input type="color" className="w-full h-10 rounded" value={brand.bg} onChange={(e)=>setBrand({...brand, bg:e.target.value})}/></div>
          </div>
          <div>
            <div className="text-xs text-white/70 mb-1">Logo (PNG)</div>
            <input type="file" accept="image/png" onChange={handleLogo} className="input"/>
          </div>
          <button onClick={generate} className="btn-primary w-full">Generate Preview</button>
          <button onClick={downloadLottie} className="btn w-full">Download Lottie JSON</button>
        </aside>

        <section className="card p-6 md:col-span-2">
          <div className="text-sm text-white/70">Intro Animation (live preview)</div>
          <div ref={containerRef} className="mt-2 h-[360px] w-full overflow-hidden rounded-2xl border border-white/10 bg-black/30"></div>
          <div className="mt-4 grid grid-cols-2 gap-4">
            <div>
              <div className="text-sm text-white/70 mb-2">Poster (static)</div>
              <div className="aspect-square overflow-hidden rounded-2xl border border-white/10 bg-black/30">
                {poster ? <img src={poster} className="h-full w-full object-cover"/> : <div className="flex h-full items-center justify-center text-white/40">No poster yet</div>}
              </div>
            </div>
            <div>
              <div className="text-sm text-white/70 mb-2">Lottie JSON (snippet)</div>
              <pre className="h-[300px] overflow-auto rounded-2xl border border-white/10 bg-black/20 p-3 text-xs">{lottieData ? JSON.stringify(lottieData, null, 2).slice(0,1200) + '…' : '—'}</pre>
            </div>
          </div>
        </section>
      </div>
    </main>
  );
}
