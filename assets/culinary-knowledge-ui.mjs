const $ = id => document.getElementById(id);
const types = {receta:"Receta", tecnica:"Técnica", plantilla:"Plantilla"};
const size = 24;
const nonempty = s => typeof s === "string" && s.trim().length > 0;
const hash = s => typeof s === "string" && /^[a-f0-9]{64}$/.test(s);
const own = (o,k) => Object.hasOwn(o,k);
const record = o => !!o && typeof o === "object" && !Array.isArray(o);
const check = ok => {if(!ok) throw new Error("Datos de conocimiento incompatibles");};
const compare = (a,b) => a < b ? -1 : a > b ? 1 : 0;
const normalize = s => s.normalize("NFD").replace(/[\u0300-\u036f]/g,"").toLowerCase();

export function knowledgeHref(n) {
  const p=n.path;
  check(nonempty(p) && p.endsWith(".md") && !/[\\:#?\u0000-\u001f\u007f]/u.test(p) &&
      p.split("/").every(x=>x && x!=="." && x!=="..") &&
      p.split("/").at(-1).toLowerCase() !== "readme.md");
  if(n.tipo==="tecnica") check(p.startsWith("00_Bases/03_Tecnicas/"));
  if(n.tipo==="plantilla") check(p.startsWith("12_Plantillas/"));
  const expected=p.slice(0,-3).split("/").map(encodeURIComponent).join("/").replace(/[!'()*]/g,c=>"%"+c.charCodeAt(0).toString(16).toUpperCase())+".html";
  check(n.href===expected);
  return expected;
}

export function validateKnowledge(v, catalog) {
  check(record(v) && v.crk_version==="0.1.0" && v.stage==="reusable_knowledge_preview" &&
    v.contract_version==="0.1.0" && v.extractor_version==="0.4.6" &&
    v.source_commit===catalog.source_commit && v.index_sha256===catalog.index_sha256 &&
    hash(v.projection_sha256) && record(v.nodes) && record(v.occurrences) && record(v.index) && record(v.inventory));
  const recipes=new Map(catalog.recipes.map(r=>[r.id,r]));
  const paths=new Set(), totals={receta:0,tecnica:0,plantilla:0};
  for(const [id,n] of Object.entries(v.nodes)){
    check(record(n) && id===n.id && nonempty(id) && own(types,n.tipo) && nonempty(n.titulo) &&
      nonempty(n.version) && hash(n.sha256) && !paths.has(n.path));
    knowledgeHref(n);paths.add(n.path);totals[n.tipo]++;
    if(n.tipo==="receta"){
      const r=recipes.get(id);check(r && r.source_path===n.path && r.href===n.href && r.title===n.titulo);recipes.delete(id);
    }
    check(own(v.index,id) && record(v.index[id]) && Array.isArray(v.index[id].incoming) && Array.isArray(v.index[id].outgoing));
  }
  check(!recipes.size && Object.keys(v.index).length===Object.keys(v.nodes).length);
  for(const [type,count] of Object.entries(totals))check(v.inventory[type]===count);
  const seenIn=new Set(),seenOut=new Set(),pairs=new Set();
  let recipeTo=0,documentTo=0;
  for(const [key,e] of Object.entries(v.occurrences)){
    check(record(e) && Number.isInteger(e.ordinal) && e.ordinal>=0 && key===e.source_id+":"+e.ordinal &&
      own(v.nodes,e.source_id) && own(v.nodes,e.target_id) &&
      (v.nodes[e.source_id].tipo==="receta") !== (v.nodes[e.target_id].tipo==="receta") &&
      typeof e.label==="string" && nonempty(e.raw_target) && typeof e.evidence==="string" &&
      (e.heading===null || typeof e.heading==="string") &&
      (e.heading_location===null || (Number.isInteger(e.heading_location)&&e.heading_location>0)) &&
      Number.isInteger(e.source_location?.start_line) && Number.isInteger(e.source_location?.end_line) &&
      e.source_location.start_line>0 && e.source_location.end_line>=e.source_location.start_line);
    if(v.nodes[e.source_id].tipo==="receta")recipeTo++;else documentTo++;
    pairs.add(JSON.stringify([e.source_id,e.target_id]));
  }
  for(const [id,idx] of Object.entries(v.index)){
    check(own(v.nodes,id));
    for(const [direction,seen,field] of [["incoming",seenIn,"target_id"],["outgoing",seenOut,"source_id"]]){
      for(const key of idx[direction]){
        check(typeof key==="string" && own(v.occurrences,key) && !seen.has(key) && v.occurrences[key][field]===id);seen.add(key);
      }
    }
  }
  const total=Object.keys(v.occurrences).length;
  check(seenIn.size===total && seenOut.size===total && v.inventory.occurrences===total && v.inventory.pairs===pairs.size &&
    v.inventory.recipe_to_document===recipeTo && v.inventory.document_to_recipe===documentTo);
  return v;
}

function el(tag,text){const n=document.createElement(tag);if(text!==undefined)n.textContent=text;return n;}
function button(text,action){const b=el("button",text);b.type="button";b.className="secondary";b.addEventListener("click",action);return b;}
function counts(v,id,d){return new Set(v.index[id][d].map(k=>v.occurrences[k][d==="incoming"?"source_id":"target_id"])).size;}

export function installKnowledgeMode(catalog){
  let view=null,loading=false,rows=[],page=0;
  function showMode(knowledge){
    $("recipe-mode").hidden=knowledge;$("knowledge-mode").hidden=!knowledge;
    $("mode-recipes").setAttribute("aria-pressed",String(!knowledge));
    $("mode-knowledge").setAttribute("aria-pressed",String(knowledge));
    if(knowledge){$("knowledge-heading").focus();load();}
    else $("mode-recipes").focus();
  }
  async function load(){
    if(view || loading)return;
    loading=true;$("knowledge-retry").hidden=true;$("knowledge-status").textContent="Cargando conocimiento…";
    try{
      const response=await fetch(new URL("../culinary_knowledge.json",import.meta.url),{cache:"no-cache"});
      if(!response.ok)throw new Error("No disponible");
      view=validateKnowledge(await response.json(),catalog);
      $("knowledge-controls").disabled=false;filter();
    }catch{
      view=null;$("knowledge-status").textContent="No se pudo cargar el conocimiento compatible. Puedes volver a Recetas.";
      $("knowledge-retry").hidden=false;
    }finally{loading=false;}
  }
  function filter(){
    if(!view)return;
    const term=normalize($("knowledge-search").value.trim()),tokens=term.split(/\s+/).filter(Boolean);
    const exact=Object.values(view.nodes).find(n=>normalize(n.id)===term);
    if(exact && $("knowledge-kind").value && $("knowledge-kind").value!==exact.tipo){
      $("knowledge-kind").value="";
    }
    const type=$("knowledge-kind").value;
    rows=Object.values(view.nodes).filter(n=>(!type||n.tipo===type) && tokens.every(token=>normalize(n.titulo+" "+n.id).includes(token)))
      .sort((a,b)=>compare(normalize(a.titulo),normalize(b.titulo))||compare(a.id,b.id));
    page=0;$("knowledge-detail").hidden=true;render();
  }
  function render(){
    const total=rows.length,pages=Math.ceil(total/size);
    $("knowledge-results-section").hidden=!total;
    $("knowledge-pagination").hidden=pages<=1;
    $("knowledge-page").textContent="Página "+(page+1)+" de "+pages;
    $("knowledge-prev").disabled=page===0;$("knowledge-next").disabled=page+1>=pages;
    $("knowledge-status").textContent=total?total+" documentos · mostrando "+(page*size+1)+"–"+Math.min(total,(page+1)*size):"Sin resultados de conocimiento."+( $("knowledge-kind").value ? " Prueba con el tipo Todos." : "");
    $("knowledge-results").replaceChildren(...rows.slice(page*size,(page+1)*size).map(n=>{
      const a=el("article"),h=el("h4",n.titulo);a.append(h,el("p",types[n.tipo]+" · "+n.id),
        el("p",counts(view,n.id,"incoming")+" documentos entrantes · "+counts(view,n.id,"outgoing")+" salientes"),
        button("Consultar "+n.id,()=>detail(n.id)));return a;
    }));
  }
  function detail(id){
    const n=view.nodes[id],content=$("knowledge-detail-content");
    $("knowledge-detail-heading").textContent=n.titulo+" · "+id;
    const source=el("a","Abrir documento original");source.href=knowledgeHref(n);
    const provenance=el("details");provenance.append(el("summary","Procedencia"),el("p","Commit: "+view.source_commit),el("p","SHA-256: "+n.sha256),el("p",n.path));
    content.replaceChildren(el("p",types[n.tipo]+" · versión "+n.version),source,provenance);
    const labels=n.tipo==="receta"?["Documentos que referencian esta receta","Documentos referenciados por esta receta"]:
      ["Recetas que referencian este documento","Recetas enlazadas desde este documento"];
    ["incoming","outgoing"].forEach((direction,i)=>{
      const section=el("section");section.className="knowledge-direction";section.dataset.direction=direction;
      const groups=new Map();
      for(const key of view.index[id][direction]){
        const e=view.occurrences[key],other=direction==="incoming"?e.source_id:e.target_id;
        if(!groups.has(other))groups.set(other,[]);groups.get(other).push(e);
      }
      section.append(el("h4",labels[i]),el("p",groups.size+" documentos · "+view.index[id][direction].length+" enlaces"));
      if(!groups.size)section.append(el("p","Sin referencias en esta dirección. No implica ausencia de aplicación."));
      for(const [other,edges] of [...groups].sort(([a],[b])=>compare(a,b))){
        const a=el("article"),node=view.nodes[other];
        a.append(el("h5",node.titulo+" · "+other),button("Consultar "+other,()=>detail(other)));
        for(const e of edges.sort((a,b)=>a.ordinal-b.ordinal)){
          const origin=view.nodes[e.source_id],originLink=el("a",origin.titulo+" ("+origin.id+")");
          originLink.href=knowledgeHref(origin);
          const originLine=el("p","Origen: ");originLine.append(originLink);
          const d=el("details");d.append(el("summary","Ver evidencia · línea "+e.source_location.start_line),
            originLine,el("p","Sección: "+(e.heading??"Sin encabezado")));
          const target=view.nodes[e.target_id],link=el("a",e.label.trim()||target.titulo);
          link.href=knowledgeHref(target);
          const reference=el("p","Referencia documental: ");reference.append(link);
          const raw=el("details");raw.append(el("summary","Ver fragmento Markdown original"),el("p","Ruta de origen: "+origin.path),el("pre",e.evidence));
          d.append(reference,raw);a.append(d);
        }
        section.append(a);
      }
      content.append(section);
    });
    $("knowledge-detail").hidden=false;$("knowledge-detail-heading").focus();
  }
  $("mode-knowledge").disabled=false;
  $("mode-knowledge").addEventListener("click",()=>showMode(true));
  $("mode-recipes").addEventListener("click",()=>showMode(false));
  $("knowledge-retry").addEventListener("click",load);
  $("knowledge-filters").addEventListener("submit",e=>{e.preventDefault();filter();});
  $("knowledge-search").addEventListener("input",filter);$("knowledge-kind").addEventListener("change",filter);
  $("knowledge-prev").addEventListener("click",()=>{if(page>0){page--;render();$("knowledge-results-heading").focus();}});
  $("knowledge-next").addEventListener("click",()=>{if((page+1)*size<rows.length){page++;render();$("knowledge-results-heading").focus();}});
}
