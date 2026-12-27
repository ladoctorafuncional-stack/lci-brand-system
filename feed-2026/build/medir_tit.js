(function(lines,body,target,bodyGap){
  const cv=document.createElement('canvas').getContext('2d');
  function find(txt){const w=document.createTreeWalker(document.getElementById('lienzo'),NodeFilter.SHOW_TEXT);let n;while(n=w.nextNode()){if(n.textContent.indexOf(txt)>=0)return n;}return null;}
  function ink(n,txt){const el=n.parentElement,el0=n.parentElement,cs=getComputedStyle(el);
    let t=txt;if(cs.textTransform==='uppercase')t=t.toUpperCase();
    cv.font=cs.fontStyle+' '+cs.fontWeight+' '+cs.fontSize+' '+cs.fontFamily;const m=cv.measureText(t);
    const i=n.textContent.indexOf(txt);const r=document.createRange();r.setStart(n,i);r.setEnd(n,i+1);const rc=r.getBoundingClientRect();
    const mk=document.createElement('span');mk.style.cssText='display:inline-block;width:0;height:0;vertical-align:baseline';
    const a=document.createRange();a.setStart(n,i);a.collapse(true);a.insertNode(mk);const base=mk.getBoundingClientRect().top;mk.remove();el0.normalize();
    return {top:base-m.actualBoundingBoxAscent,bot:base+m.actualBoundingBoxDescent,el:el0};}
  const out={gaps:[],fs:[]};
  const items=[];const _base=function(el){return el};
  for(const l of lines){const n=find(l);if(!n)return {err:'no '+l};items.push(ink(find(l),l));}
  for(let k=1;k<items.length;k++){
    if(target){const d=target-(items[k].top-items[k-1].bot);const el=items[k].el;el.parentElement.style.display='flow-root';el.style.marginTop=((parseFloat(getComputedStyle(el).marginTop)||0)+d)+'px';
      for(let j=0;j<items.length;j++)items[j]=ink(find(lines[j]),lines[j]);}
    out.gaps.push(Math.round((items[k].top-items[k-1].bot)*10)/10);}
  if(body){const n=find(body);const first=body;const b=ink(n,first.length>40?first.slice(0,Math.min(first.length,30)):first);
    const last=items[items.length-1];let g=b.top-last.bot;
    if(bodyGap!=null){const d=bodyGap-g;let a=b.el;const root=items[items.length-1].el.parentElement;if(root.contains(b.el)){while(a.parentElement&&a.parentElement!==root)a=a.parentElement;}else{while(a.parentElement&&!a.parentElement.contains(root))a=a.parentElement;a.parentElement.style.display='flow-root';}if(getComputedStyle(a).display==='inline-block')a.style.display='block';a.style.marginTop=((parseFloat(getComputedStyle(a).marginTop)||0)+d)+'px';const b2=ink(find(body),first.slice(0,30));const L2=ink(find(lines[lines.length-1]),lines[lines.length-1]);g=b2.top-L2.bot;}
    out.body=Math.round(g*10)/10;}
  return out;})
