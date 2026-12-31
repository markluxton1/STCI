const fs=require('fs'),vm=require("vm")
const source=fs.readFileSync('STCI-moving-marks.html','utf8').split('<script>')[1].split('</script>')[0];
for(const W of [295,345,475,1000]){
 const svg={},width=W===1000?476:W;
 const get =id=>svg[id]??(svg[id]={clientWidth:id==="spectrum"?W:width,clientHeight:id==="spectrum"?121:182,value:0,setAttribute(){},addEventListener(){}});
 const ctx=vm.createContext({document:{getElementById:get},window:{addEventListener(){}}});
 vm.runInContext(source,ctx)
 for(let i=-36;i<=36;i++){
  let S=i/2000
  get('s').value=S
  let info=vm.runInContext('render();compute(' + S + ')',ctx)
  if(info.zeros.length!== (i===0?10:11) ||!(info.xi>.5&&info.xi<1)||info.zeros.some((z,j)=>!(z>info.distinct[j]&&z<info.distinct[j+1]))||i!==0&&!info.zeros.some(z=>Math.abs(z-1-S*info.xi)<1e-12))throw Error([W,S])
  if([0,36].includes(i)){
  const body="<svg xmlns='http://www.w3.org/2000/svg' width='"+(W===1000?1000:width)+"' height='530'><style>text{font:14px Georgia;fill:#475c68}.bold{font:bold 13px sans-serif;fill:#182936}.small{font:12px sans-serif}.value{font:18px Georgia;fill:#b53d20}</style><rect width='100%' height='100%' fill='#fffefa'/><g>"+get('spectrum').innerHTML+"</g><g transform='translate(0,135)'>"+get('collision').innerHTML+"</g><g transform='translate(0,330)'>"+get('exceptional').innerHTML+"</g></svg>";
  fs.writeFileSync(W+"-"+i+".svg",body)
  }
 }
}
console.log("All sampled zeros and intervals checked.");
