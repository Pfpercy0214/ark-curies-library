function calculate(p){
 const h=x=>x>=1?1:3*x*x-2*x*x*x, f=u=>1+p.B*h(u/p.s_J_m3), u=r=>p.TSI/p.c/r**2, bb=T=>p.rad_constant*T**4;
 const low=bb(4),high=bb(300),fc=f(low),fw=f(high),fa=f(u(p.a_AU*(1+p.e))),fp=f(u(p.a_AU*(1-p.e)));
 const transfer=l=>(2*l+1)*fw/(l*fc+(l+1)*fw);
 const results={u_cold:low,u_warm:high,u_mercury_apo:u(p.a_AU*(1+p.e)),u_mercury_peri:u(p.a_AU*(1-p.e)),f_cold:fc,f_warm:fw,homogeneous_warm_over_cold:fc/fw,homogeneous_contrast_ppm:1e6*(fc/fw-1),mercury_f_apo:fa,mercury_f_peri:fp,mercury_force_ratio_normalized:fa/fp,mercury_extra_precession_mas_cy:fa===fp?0:null,embedded_sphere_l1:transfer(1),embedded_sphere_l2:transfer(2),observed_warm1_over_cold_ppm:1e6*(p.source_values.warm1/p.source_values.cold-1),observed_warm2_over_cold_ppm:1e6*(p.source_values.warm2/p.source_values.cold-1)};
 const checks={radiation_free:f(0)===1,monotone:[0,.1,.5,.9,1,10].every((x,i,a)=>i===0||f(x*p.s_J_m3)>=f(a[i-1]*p.s_J_m3)),exact_plateau:fa===fp&&fa===fw,ten_percent:Math.abs(1/fw-.9)<1e-14,homogeneous_screen_failure:Math.abs(results.homogeneous_contrast_ppm)>p.screen_ppm,embedded_is_not_uniform:Math.abs(transfer(2)-fw/fc)>1e-3,zero_contrast_control:(2*2+1)*fw/(2*fw+3*fw)===1};
 return {results,checks};
}
const spec={
  "mode": "conditional derivation and known-target feasibility screen; no fit",
  "model": "R2B-compact-plateau-v1",
  "law": "kappa=A*abs(theta)*f(u), f=1+B*h(u/s), h=3x^2-2x^3 for 0<=x<1, h=1 for x>=1",
  "B": 0.1111111111111111,
  "s_J_m3": 1e-9,
  "selection": "synthetic counterexample fixed to 10% homogeneous suppression, scale illustrative not independently derived; not an empirical candidate fit",
  "u_background": 0,
  "TSI": 1360.8,
  "c": 299792458,
  "AU": 149597870700,
  "a_AU": 0.38709927,
  "e": 0.20563593,
  "rad_constant": 7.565733250033929e-16,
  "temperatures_K": [
    4,
    300
  ],
  "screen_ppm": 1000,
  "screen_reason": "deliberate gross contrast tolerance, not statistical bound; only if uniform baths and comparable calibrated G",
  "source_values": {
    "cold": 6.67433,
    "cold_u": 0.00013,
    "warm1": 6.674184,
    "warm2": 6.674484,
    "warm1_ppm": 11.64,
    "warm2_ppm": 11.61
  }
};
console.log(JSON.stringify(calculate(spec),null,2));
