function primary(){
 const c=299792458,sigma=5.670374419e-8,H=0.01438776877,s=1e-9,a=0.0127/2,Tc=5,Tw=295;
 const u=T=>4*sigma*T**4/c,uc=u(Tc),uw=u(Tw);
 const p=(T,L)=>{const x=H/(T*L*1e-6);let y=0;for(let n=1;n<=100;n++)y+=Math.exp(-n*x)*(x**3/n+3*x*x/n**2+6*x/n**3+6/n**4);return y*15/Math.PI**4};
 const q=z=>0.5*(1-z/Math.hypot(z,a)),qcrit=(s-uc)/(uw-uc),zcrit=a*(1-2*qcrit)/Math.sqrt(4*qcrit*(1-qcrit));
 const wavelengths=[2.2,5,7,10],bands=wavelengths.map(L=>({L_um:L,warm_fraction:p(Tw,L),cold_fraction:p(Tc,L)}));
 const rows=[0.03,0.0635,0.1,0.1875,0.25].map(z=>({z_m:z,q:q(z),unfiltered_u_over_s:(uc+q(z)*(uw-uc))/s,grey_threshold:qcrit/q(z),ideal_shortpass_u_over_s:bands.map(b=>(uc+q(z)*(uw*b.warm_fraction-uc*b.cold_fraction))/s)}));
 const checks={positive_q:rows.every(r=>r.q>0&&r.q<0.5),monotone_q:rows.every((r,i)=>i===0||r.q<rows[i-1].q),band_monotone:bands.every((b,i)=>b.warm_fraction>0&&b.warm_fraction<1&&(i===0||b.warm_fraction>bands[i-1].warm_fraction)),grey_substitution:rows.every(r=>Math.abs((uc+r.q*r.grey_threshold*(uw-uc))/s-1)<1e-12),aperture_inverse:Math.abs(q(zcrit)-qcrit)<1e-15};
 return {uc,uw,qcrit,zcrit,bands,rows,beam_irradiance_W_m2:c*(s-uc),beam_power_W_for_1mm2:c*(s-uc)*1e-6,checks}
}
console.log(JSON.stringify(primary(),null,2));
