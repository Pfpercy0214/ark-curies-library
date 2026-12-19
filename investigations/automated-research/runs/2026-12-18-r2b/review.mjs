function review(){
 const w=10/9,c=1+(1/9)*(3*(7.565733250033929e-16*4**4/1e-9)**2-2*(7.565733250033929e-16*4**4/1e-9)**3);
 const rows=[];for(const l of [1,2,3]){const b=l*(w-c)/(l*c+(l+1)*w);const d=1+b;rows.push({l,b,d,value_jump:d-(1+b),flux_jump:c*l*d-w*(l-(l+1)*b),homogeneous_gain:w/c,independent_agreement:Math.abs(d-(2*l+1)*w/(l*c+(l+1)*w))<1e-14});}
 const g1=6.674184,g2=6.674484,gc=6.67433;return {rows,checks:rows.every(x=>Math.abs(x.flux_jump)<1e-14&&x.independent_agreement),observed_difference_ppm:1e6*(g2/g1-1),approx_combined_u_ppm:[Math.hypot(.00013/gc*1e6,11.64),Math.hypot(.00013/gc*1e6,11.61)],nist_landing_page_relative_u_ppm:.00020/6.67366*1e6,nist_journal_relative_u_ppm:.00038/6.67387*1e6};
}
console.log(JSON.stringify(review(),null,2));
