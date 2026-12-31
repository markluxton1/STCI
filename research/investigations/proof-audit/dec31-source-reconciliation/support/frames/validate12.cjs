const fs=require('fs'),vm=require('vm'),assert=require('assert')
const src='STCI-plane-quadric.html'; const s=fs.readFileSync(src,'utf8');
const ids=Array.from(s.matchAll(/ id="([\w-]+)"/g),m=>m[1])
const obj=Object.fromEntries(ids.map(id=>[id,{value:id==="t"?140:0,setAttribute(k,v){this[k]=v}}]))
vm.runInNewContext(s.split('<script>')[1].split('</script>')[0],{document:{getElementById:k=>obj[k]}})
function make(t) {
 let copy=s;
 for(const id of ids){
 let z=obj[id],v=z.textContent||z.innerHTML;
 if(v)copy=copy.replace(new RegExp('(<[^>]*? id="'+id+'"[^>]*>).*?(</(?:g|text|output|div|p)>)'),(_,a,b)=>a+v+b)
 }
 copy=copy.replace('<path id="level" stroke','<path id="level" d="'+obj.level.d+'" stroke');
 let svgs=Array.from(copy.matchAll(/<svg[\s\S]*?<\/svg>/g)).map(m=>m[0])
 for(let j=0;j<2;j++)fs.writeFileSync('svg'+t+'_'+j+'.svg',svgs[j].replace('<svg ','<svg width="390" height="212" xmlns="http://www.w3.org/2000/svg" '))
 if(t===140){fs.writeFileSync('sanity.html',copy)}
}
make(140)
for(let i=0;i<=200;i++){
 obj.t.value=i;obj.t.oninput();for(let k of ['roots','pairP','pairM','fibers','values','read','coords']) assert(!/NaN|undefined/.test(obj[k].textContent||obj[k].innerHTML));
 let pts=Array.from(obj.fibers.innerHTML.matchAll(/cx="([^"]+)" cy="([^"]+)"/g),x=>[Number(x[1]),Number(x[2])])
 assert(pts.length===2)
 for(let [x,y] of pts) assert(Math.abs((x-211)**2/780**2 - (168-y)/3600)<1e-8)
}
obj.zero.onclick();make(0);console.log(obj.values.textContent,obj.read.innerHTML)
obj.reset.onclick();console.log(obj.values.textContent,obj.read.innerHTML)
