'use strict';
function bank(a,n,na,nn,p,assets,equity){
 if(![a,n,na,nn,p,assets,equity].every(Number.isFinite)||a<=0||na<=0||assets<=0||equity===0||n<0||n>a||nn<0||nn>na)throw Error('Positive advances and assets, nonzero equity and bounded NPAs required');
 return [n/a,nn/na,p/assets,p/equity];
}
function growth(current,previous){if(![current,previous].every(Number.isFinite)||previous===0)throw Error('Finite values and nonzero previous value required');return (current-previous)/previous;}
function dcf(flows,r,g){if(!flows.length||![...flows,r,g].every(Number.isFinite)||r<=g||g<=-1)throw Error('Require cash flows and discount rate > terminal growth > -100%');const n=flows.length,terminal=flows[n-1]*(1+g)/(r-g),value=flows.reduce((a,x,i)=>a+x/(1+r)**(i+1),0)+terminal/(1+r)**n;if(!Number.isFinite(value))throw Error('Numerical overflow');return value;}
function volatility(returns,periods){if(returns.length<2||!returns.every(Number.isFinite)||!Number.isFinite(periods)||periods<=0)throw Error('At least two finite returns and positive annualization factor required');const m=returns.reduce((a,b)=>a+b,0)/returns.length;return Math.sqrt(returns.reduce((a,b)=>a+(b-m)**2,0)/(returns.length-1)*periods);}
if(typeof module!=='undefined')module.exports={bank,growth,dcf,volatility};
if(typeof document!=='undefined'){
 const pct=x=>(x*100).toFixed(2)+'%',list=s=>{const a=s.split(',');if(a.length>5000||a.some(x=>!x.trim()||!Number.isFinite(Number(x))))throw Error('Enter valid comma-separated numbers');return a.map(Number);};
 const calculations={bank:d=>bank(...['a','n','na','nn','p','assets','equity'].map(k=>Number(d.get(k)))).map((x,i)=>['GNPA','NNPA','ROA','ROE'][i]+': '+pct(x)).join('\n'),growth:d=>pct(growth(Number(d.get('current')),Number(d.get('previous')))),dcf:d=>dcf(list(d.get('flows')),Number(d.get('rate'))/100,Number(d.get('g'))/100).toLocaleString('en-IN',{maximumFractionDigits:2}),vol:d=>pct(volatility(list(d.get('returns')),Number(d.get('periods'))))};
 for(const [id,fn] of Object.entries(calculations)){const f=document.getElementById(id),out=f.querySelector('output');const run=()=>{try{out.textContent=fn(new FormData(f));}catch(e){out.textContent=e.message;}};f.addEventListener('submit',e=>{e.preventDefault();run();});run();}
}
