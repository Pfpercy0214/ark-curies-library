function primary(){
 const s=1e-9,B=1/9,c=299792458,sigma=5.670374419e-8,G=6.67430e-11, a=.1,b=.12,r=.04,D=.25,M=1,m=.05,beta=Math.PI/4;
 const u=T=>4*sigma*T**4/c, f=u=>{let x=Math.min(1,u/s);return 1+B*(3*x*x-2*x*x*x)},fw=f(u(300)), fs=1, z=Math.cos(beta);
 function transfer(l,fc,fs,fw){let C=(l+1+l*fc/fs)/(2*l+1),E=l*(1-fc/fs)/(2*l+1)*(a/b)**(2*l+1);return (2*l+1)*fw/((l*fs+(l+1)*fw)*C+(l+1)*(fw-fs)*E)}
 function torque(fc,fs,fw,L=40){let p0=1,p1=z,q0=0,q1=1,sum=0;for(let l=2;l<=L;l++){let p=((2*l-1)*z*p1-(l-1)*p0)/l,q=((2*l-1)*(p1+z*q1)-(l-1)*q0)/l;if(l%2===0)sum+=transfer(l,fc,fs,fw)*(r/D)**l*q;[p0,p1]=[p1,p];[q0,q1]=[q1,q]}return 8*m*G*M/D*Math.sin(beta)*sum}
 const ref=torque(fw,fs,fw),nullTau=torque(1,1,1),crit=(s-u(4))/(u(300)-u(4));
 const rows=[4,20,30,40,77,300].map(T=>({T,u:u(T),fc:f(u(T)),torque:torque(f(u(T)),fs,fw),contrast:torque(f(u(T)),fs,fw)/ref-1}));
 const leaks=[0,1e-6,1e-5,1e-4,crit,1e-3].map(e=>{let uc=(1-e)*u(4)+e*u(300);return {e,u:uc,contrast:torque(f(uc),fs,fw)/ref-1}});
 const noShell=torque(f(u(4)),fw,fw)/torque(fw,fw,fw)-1;
 const direct=4*m*G*M*D*r*Math.sin(beta)*(1/(D*D+r*r-2*D*r*z)**1.5-1/(D*D+r*r+2*D*r*z)**1.5);
 const checks={null_direct:Math.abs(nullTau/direct-1)<1e-13,convergence:Math.abs(torque(f(u(4)),fs,fw,20)/torque(f(u(4)),fs,fw,40)-1)<1e-12,equal_coefficients:Math.abs(transfer(2,fw,fw,fw)-1)<1e-14,single_interface:Math.abs(transfer(2,1,fw,fw)-5*fw/(2+3*fw))<1e-14,plateau:rows.slice(3).every(x=>x.contrast===0),monotone:rows.every((x,i)=>!i||x.contrast<=rows[i-1].contrast),leak_saturation:Math.abs(leaks[4].contrast)<1e-14};
 return {reference_torque_Nm:ref,null_torque_Nm:nullTau,direct_null_Nm:direct,rows,leaks,threshold_K:(s*c/(4*sigma))**.25,leak_threshold:crit,no_shell_contrast:noShell,quadrupole_contrast:transfer(2,f(u(4)),fs,fw)/transfer(2,fw,fs,fw)-1,pressure_torque_scale_Nm:2*r*Math.PI*.01**2*u(300),photon_mass_equivalent_kg:4*Math.PI*a**3/3*(u(300)-u(4))/c**2,checks}
}
console.log(JSON.stringify(primary(),null,2));
