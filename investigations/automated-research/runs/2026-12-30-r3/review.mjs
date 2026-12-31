function review(){
 const a=.1,b=.12,r=.04,D=.25,m=.05,M=1,G=6.67430e-11,fw=10/9,fs=1,fc=1.000000012502724,beta=Math.PI/4;
 function solve(l,fc,fs,fw){
  let t=a/b,k=t**(-l-1),j=t**l;
  let A=[[j,-j,-k,0,0],[fc*l*j,-fs*l*j,fs*(l+1)*k,0,0],[0,1,1,-1,1],[0,fs*l,-fs*(l+1),fw*(l+1),fw*l]];
  let original=A.map(row=>row.slice());
  for(let i=0;i<4;i++){let p=i;for(let k=i+1;k<4;k++)if(Math.abs(A[k][i])>Math.abs(A[p][i]))p=k;[A[i],A[p]]=[A[p],A[i]];let scale=A[i][i];A[i]=A[i].map(x=>x/scale);for(let j=0;j<4;j++)if(j!==i){let s=A[j][i];A[j]=A[j].map((v,k)=>v-s*A[i][k])}}
  let x=A.map(row=>row[4]);let resid=original.map(row=>Math.abs(row.slice(0,4).reduce((v,c,i)=>v+c*x[i],0)-row[4])/Math.max(1,Math.abs(row[4]),...row.slice(0,4).map((c,i)=>Math.abs(c*x[i]))));
  return {gain:x[0],residual:Math.max(...resid)}
 }
 const P=(l,z)=>{let p=1,q=z;for(let k=2;k<=l;k++)[p,q]=[q,((2*k-1)*z*q-(k-1)*p)/k];return l===0?p:q};
 function energy(phi,fc){let z=Math.cos(phi-beta),sum=0;for(let l=2;l<=40;l+=2)sum+=solve(l,fc,fs,fw).gain*(r/D)**l*P(l,z);return -4*m*G*M/D*sum}
 function torque(fc){let h=1e-4;return -2*(energy(-2*h,fc)-8*energy(-h,fc)+8*energy(h,fc)-energy(2*h,fc))/(12*h)}
 const tC=torque(fc),tW=torque(fw),pC=4.312970786820521e-12,pW=4.133659067806962e-12;
 let modes=[2,4,6,10,20,40].map(l=>({l,...solve(l,fc,fs,fw)}));
 let maxres=Math.max(...modes.map(x=>x.residual));
 return {cold_torque_Nm:tC,warm_torque_Nm:tW,contrast:tC/tW-1,cold_relative_error:tC/pC-1,warm_relative_error:tW/pW-1,modes,maxres,checks:{cold:Math.abs(tC/pC-1)<1e-9,warm:Math.abs(tW/pW-1)<1e-9,flux_value_residual:maxres<1e-12,homogeneous:Math.abs(solve(2,1,1,1).gain-1)<1e-14}}
}
console.log(JSON.stringify(review(),null,2));
