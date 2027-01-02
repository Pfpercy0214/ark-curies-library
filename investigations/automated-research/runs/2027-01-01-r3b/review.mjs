function review(){
 const c=299792458,sigma=5.670374419e-8,H=0.01438776877,T=295,a=0.00635;
 function simpson(fn,lo,hi,n=20000){const d=(hi-lo)/n;let v=fn(lo)+fn(hi);for(let i=1;i<n;i++)v+=(i%2?4:2)*fn(lo+i*d);return v*d/3}
 const integrand=x=>x===0?0:x**3/Math.expm1(x),full=simpson(integrand,0,100);
 const bands=[2.2,5,7,10].map(L=>simpson(integrand,H/(T*L*1e-6),100)/full);
 const q=[0.03,0.0635,0.1,0.1875,0.25].map(z=>simpson(r=>z*r/(2*(z*z+r*r)**1.5),0,a));
 const refBands=[4.5370954485217067e-7,0.01142284683672408,0.07715784481611868,0.261902845117415],refQ=[0.010837850138014749,0.0024814048950054235,0.001005024137806898,0.0002864913576334227,0.00016121199854274293];
 const bandRel=Math.max(...bands.map((x,i)=>Math.abs(x/refBands[i]-1))),qRel=Math.max(...q.map((x,i)=>Math.abs(x/refQ[i]-1)));
 const u=(T)=>4*sigma*T**4/c,gray=(1e-9-u(5))/(q[1]*(u(295)-u(5)));
 return {full,bands,q,bandRel,qRel,grey_at_63_5mm:gray,checks:{planck_normalization:Math.abs(full/(Math.PI**4/15)-1)<1e-10,band_agreement:bandRel<1e-8,angular_agreement:qRel<1e-10,grey_agreement:Math.abs(gray/0.07030041745845027-1)<1e-10}}
}
console.log(JSON.stringify(review(),null,2));
