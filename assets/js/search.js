/* Client-side search over data/nodes.json. Works with ?q= from the header search. */
(function(){
  var root=document.body.getAttribute('data-root')||'';
  var form=document.getElementById('search-form');
  var input=document.getElementById('q');
  var list=document.getElementById('search-results');
  var status=document.getElementById('search-status');
  var data=null;
  var TYPE_LABEL={root:'Home',primary_branch:'Primary branch',supporting_collection:'Supporting knowledge',capability_module:'Capability module',supporting_knowledge:'Supporting knowledge node',research_collection:'Research',application_collection:'Applications',application:'Existing application (external)',navigation:'Navigation',module_publication:'Module publication'};
  function norm(s){return (s||'').toString().toLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g,'').replace(/[–—-]/g,' ');}
  function esc(s){return String(s).replace(/[&<>"']/g,function(c){return {'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c];});}
  function href(n){ if(n.external) return n.canonical_url; var base=document.body.getAttribute('data-base'); return n.canonical_url.replace(base, root); }
  function filters(){ return Array.prototype.slice.call(document.querySelectorAll('input[name=type]:checked')).map(function(i){return i.value;}); }
  function group(t){ if(t==='capability_module') return 'modules'; if(t==='supporting_knowledge') return 'supporting'; if(t==='application') return 'applications'; return 'pages'; }
  function run(){
    if(!data) return;
    var q=norm(input.value).trim(); var terms=q.split(/\s+/).filter(Boolean);
    var f=filters();
    var res=data.nodes.filter(function(n){return f.indexOf(group(n.node_type))>=0;});
    if(terms.length){
      res=res.map(function(n){
        var id=norm(n.id).replace(/\s/g,'').replace('.','');
        var title=norm(n.title), hay=norm([n.id,n.id.replace('.',''),n.title,n.description,(n.keywords||[]).join(' '),(n.tags||[]).join(' ')].join(' '));
        var score=0, ok=true;
        terms.forEach(function(t){ var tt=t.replace('.',''); if(hay.indexOf(t)<0 && hay.indexOf(tt)<0){ok=false;} if(title.indexOf(t)===0) score+=5; else if(title.indexOf(t)>=0) score+=3; if(id===tt) score+=10; });
        return {n:n,ok:ok,score:score};
      }).filter(function(x){return x.ok;}).sort(function(a,b){return b.score-a.score;}).map(function(x){return x.n;});
    }
    list.innerHTML=res.map(function(n){
      var dev=n.publication_status==='under_development'?' <span class="badge badge-dev">Under development</span>':'';
      var ext=n.external?' class="ext" rel="noopener"':'';
      return '<li><a href="'+esc(href(n))+'"'+ext+'><span class="node-id">'+esc(n.id)+'</span>'+esc(n.title)+'</a>'+dev+'<p>'+esc(TYPE_LABEL[n.node_type]||n.node_type)+' — '+esc(n.description)+'</p></li>';
    }).join('');
    status.textContent=res.length+' result'+(res.length===1?'':'s')+(q?' for “'+input.value.trim()+'”':'')+'.';
    try{ var u=new URL(location.href); if(input.value.trim()) u.searchParams.set('q',input.value.trim()); else u.searchParams.delete('q'); history.replaceState(null,'',u); }catch(e){}
  }
  fetch(root+'data/nodes.json').then(function(r){return r.json();}).then(function(j){data=j; run();}).catch(function(){status.textContent='Search index could not be loaded. Please use the Master Index.';});
  var p=new URLSearchParams(location.search); if(p.get('q')) input.value=p.get('q');
  form.addEventListener('submit',function(e){e.preventDefault();run();});
  input.addEventListener('input',run);
  Array.prototype.forEach.call(document.querySelectorAll('input[name=type]'),function(i){i.addEventListener('change',run);});
})();
