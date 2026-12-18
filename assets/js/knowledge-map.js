/* Interactive knowledge map generated from data/nodes.json + data/relationships.json.
   SVG, no dependencies. Layout is computed from node types, so new nodes appear automatically. */
(function(){
  var svg=document.getElementById('map-svg'); if(!svg) return;
  var NS='http://www.w3.org/2000/svg';
  var root=document.body.getAttribute('data-root')||'';
  var base=document.body.getAttribute('data-base');
  var detail=document.getElementById('map-detail');
  var statusEl=document.getElementById('map-status');
  var W=1000,H=760;
  var vp, nodesById={}, positions={}, elems={}, edgeElems=[], rels=[], nodes=[];
  var view={x:0,y:0,k:1}, selected=null, showApps=false;
  var filters={mental:true,physical:true,supporting:true,apps:false};

  function el(name,attrs,parent){var e=document.createElementNS(NS,name);for(var a in attrs)e.setAttribute(a,attrs[a]);if(parent)parent.appendChild(e);return e;}
  function hrefOf(n){ if(n.external) return n.canonical_url; return n.canonical_url.replace(base,root); }
  function branchOf(n){
    if(n.node_type==='application') return 'apps';
    if(n.id==='MENTAL'||n.parent_node==='MENTAL') return 'mental';
    if(n.id==='PHYSICAL'||n.parent_node==='PHYSICAL') return 'physical';
    if(n.node_type==='supporting_knowledge'||n.node_type==='supporting_collection') return 'supporting';
    return 'root';
  }
  var COLORS={root:'#24324a',mental:'#343a8f',physical:'#0b6357',supporting:'#8a6230',apps:'#ffffff'};

  // Pill layout: each leaf node is a rounded rectangle containing its ID and wrapped title,
  // so labels never collide. Columns are computed from node counts, so new nodes fit automatically.
  var mobileMode=false;
  var PILL_W=236, PILL_H=58, KPILL_W=172, ROW=72;
  function layout(){
    var M=nodes.filter(function(n){return n.node_type==='capability_module'&&n.parent_node==='MENTAL';});
    var P=nodes.filter(function(n){return n.node_type==='capability_module'&&n.parent_node==='PHYSICAL';});
    var K=nodes.filter(function(n){return n.node_type==='supporting_knowledge';});
    var mCols=M.length>12?2:1, pCols=P.length>12?2:1;
    var kCols=K.length>10?2:1;
    var svgW=svg.getBoundingClientRect().width||1000;
    if(svgW<640){
      // Narrow screens: stack the groups vertically at near 1:1 scale so labels stay legible; pan vertically.
      W=Math.max(320,Math.round(svgW));
      var pw=W-28, kw=(W-28-10)/2;
      var y=20;
      positions['HV.00']={x:W/2,y:y+19}; y+=38+34;
      function group(hub,list,cols,w){
        positions[hub]={x:W/2,y:y+19}; y+=38+22;
        var per=Math.ceil(list.length/cols), gapx=10;
        var blockW=cols*w+(cols-1)*gapx;
        list.forEach(function(n,i){ var c=Math.floor(i/cols), r=i%cols;
          positions[n.id]={x:W/2-blockW/2+w/2+r*(w+gapx),y:top0(c),w:w}; });
        function top0(c){ return y+c*ROW+PILL_H/2; }
        y+=per*ROW+26;
      }
      group('MENTAL',M,1,pw);
      group('PHYSICAL',P,1,pw);
      group('KNOWLEDGE',K,2,kw);
      var A=nodes.filter(function(n){return n.node_type==='application';});
      A.forEach(function(n,i){positions[n.id]={x:W/2,y:y+i*48+17,w:pw};});
      H=y+(A.length?A.length*48:0)+20;
      mobileMode=true;
      return;
    }
    mobileMode=false;
    var leftW=mCols*PILL_W+(mCols-1)*12, rightW=pCols*PILL_W+(pCols-1)*12, midW=kCols*KPILL_W+(kCols-1)*10;
    var gap=46, total=leftW+midW+rightW+gap*2;
    W=Math.max(1000,total+40);
    var x0=(W-total)/2;
    var leftC=x0+leftW/2, midC=x0+leftW+gap+midW/2, rightC=x0+leftW+gap+midW+gap+rightW/2;
    var rowsMax=Math.max(Math.ceil(M.length/mCols),Math.ceil(P.length/pCols),Math.ceil(K.length/kCols),1);
    var top=196;
    H=top+rowsMax*ROW+70;
    positions['HV.00']={x:W/2,y:40};
    positions['MENTAL']={x:leftC,y:112};
    positions['KNOWLEDGE']={x:midC,y:112};
    positions['PHYSICAL']={x:rightC,y:112};
    function place(list,cols,cx,w,gapx){
      var per=Math.ceil(list.length/cols);
      list.forEach(function(n,i){
        var c=Math.floor(i/per), r=i%per;
        var blockW=cols*w+(cols-1)*gapx;
        positions[n.id]={x:cx-blockW/2+w/2+c*(w+gapx),y:top+r*ROW+PILL_H/2,w:w};
      });
    }
    place(M,mCols,leftC,PILL_W,12); place(P,pCols,rightC,PILL_W,12); place(K,kCols,midC,KPILL_W,10);
    var A=nodes.filter(function(n){return n.node_type==='application';});
    A.forEach(function(n,i){positions[n.id]={x:W/2+(i-(A.length-1)/2)*175,y:H-30,w:160};});
  }

  function applyView(){ vp.setAttribute('transform','translate('+view.x+' '+view.y+') scale('+view.k+')'); }
  function fit(){
    view.k=1; view.x=0; view.y=0;
    if(mobileMode){
      var r=svg.getBoundingClientRect();
      if(r.width && r.height){
        var s0=Math.min(r.width/W, r.height/H);      // default meet scale
        var want=r.width/W;                          // scale that fills the width
        view.k=want/s0;
        var offX=(r.width-W*s0)/2, offY=(r.height-H*s0)/2;
        view.x=-offX/s0; view.y=-offY/s0 + 6;         // align top-left
      }
    }
    applyView();
  }
  function zoomAt(f,cx,cy){
    var nk=Math.min(6,Math.max(0.35,view.k*f)); f=nk/view.k;
    view.x=cx-(cx-view.x)*f; view.y=cy-(cy-view.y)*f; view.k=nk; applyView();
  }
  function toSvg(clientX,clientY){
    var pt=svg.createSVGPoint(); pt.x=clientX; pt.y=clientY; var m=svg.getScreenCTM(); return m?pt.matrixTransform(m.inverse()):{x:W/2,y:H/2};
  }

  function shortTitle(t,max){ if(t.length<=max) return t; var cut=t.slice(0,max-1); var sp=cut.lastIndexOf(' '); return (sp>6?cut.slice(0,sp):cut)+'…'; }

  function visible(n){ var b=branchOf(n); if(b==='apps') return filters.apps; if(b==='root') return true; return filters[b]; }

  function draw(){
    while(svg.firstChild) svg.removeChild(svg.firstChild);
    var title=el('title',{id:'map-svg-title'},svg); title.textContent='Knowledge map of Human Vitality';
    vp=el('g',{id:'viewport'},svg);
    var eg=el('g',{'class':'edges'},vp), ng=el('g',{'class':'nodes'},vp);
    edgeElems=[]; elems={};
    var drawn={};
    function addEdge(a,b,cls){
      if(!positions[a]||!positions[b]) return;
      var key=a<b?a+'|'+b:b+'|'+a; if(drawn[key]) return; drawn[key]=1;
      var p=positions[a],q=positions[b];
      var mx=(p.x+q.x)/2, my=(p.y+q.y)/2;
      var path;
      if(cls==='structural' && (a==='HV.00'||b==='HV.00'||nodesById[a].node_type==='primary_branch'||nodesById[b].node_type==='primary_branch'||a==='KNOWLEDGE'||b==='KNOWLEDGE')){
        path='M'+p.x+' '+p.y+' C '+p.x+' '+my+', '+q.x+' '+my+', '+q.x+' '+q.y;
      } else { path='M'+p.x+' '+p.y+' L '+q.x+' '+q.y; }
      var e=el('path',{d:path,'class':'edge '+cls},eg);
      edgeElems.push({el:e,a:a,b:b});
    }
    // structural edges from parent_node
    nodes.forEach(function(n){
      if(!positions[n.id]||!n.parent_node||!positions[n.parent_node]) return;
      if(n.node_type==='application') return;
      addEdge(n.id,n.parent_node,'structural');
    });
    // supporting nodes grouped under other supporting nodes: also connect to collection lightly -> via parent chain; ok
    rels.forEach(function(r){
      if(r.type==='is_component_of') return;
      if(!positions[r.source]||!positions[r.target]) return;
      addEdge(r.source,r.target,r.type==='has_practical_resource'?'app':'cross');
    });
    nodes.forEach(function(n){
      if(!positions[n.id]) return;
      var b=branchOf(n), p=positions[n.id];
      var g=el('g',{'class':'map-node','data-id':n.id,tabindex:'0',role:'link','aria-label':n.id+' '+n.title+(n.publication_status==='under_development'?' (under development)':'')},ng);
      g.setAttribute('transform','translate('+p.x+' '+p.y+')');
      if(n.node_type==='root'||n.node_type==='primary_branch'||n.node_type==='supporting_collection'){
        var w=n.node_type==='root'?190:170;
        el('rect',{x:-w/2,y:-19,width:w,height:38,rx:10,fill:COLORS[b]},g);
        var t=el('text',{'text-anchor':'middle',y:5,fill:'#fff'},g); t.setAttribute('fill','#fff'); t.style.fontWeight='700'; t.style.fontSize='14px';
        t.textContent=n.node_type==='root'?'Human Vitality':n.title;
      } else if(n.node_type==='application'){
        var aw=(p.w||160);
        el('rect',{x:-aw/2,y:-17,width:aw,height:34,rx:6,fill:'#fff7e8',stroke:'#8a5a12','stroke-width':2,'stroke-dasharray':'4 3'},g);
        var t2=el('text',{'text-anchor':'middle',y:5},g); t2.style.fontSize='12px'; t2.textContent=n.id+' '+shortTitle(n.title,20);
      } else {
        var w=p.w||PILL_W, supporting=n.node_type==='supporting_knowledge';
        el('rect',{x:-w/2,y:-PILL_H/2,width:w,height:PILL_H,rx:9,fill:supporting?'#fbf6ee':'#ffffff',stroke:COLORS[b],'stroke-width':2},g);
        el('rect',{x:-w/2,y:-PILL_H/2,width:7,height:PILL_H,rx:3,fill:COLORS[b]},g);
        var idt=el('text',{x:-w/2+16,y:-PILL_H/2+17},g); idt.style.fontWeight='700'; idt.style.fontSize='12px'; idt.setAttribute('fill',COLORS[b]); idt.textContent=n.id;
        var maxc=supporting?22:30;
        var words=n.title.split(' '), lines=[''], li=0;
        words.forEach(function(wd){ if((lines[li]+' '+wd).trim().length>maxc && lines[li]){ li++; lines[li]=''; } lines[li]=(lines[li]+' '+wd).trim(); });
        if(lines.length>2){ lines=[lines[0],lines.slice(1).join(' ')]; if(lines[1].length>maxc+4) lines[1]=shortTitle(lines[1],maxc+3); }
        var y0=lines.length===1?8:3;
        lines.forEach(function(Ln,k){ var t=el('text',{x:-w/2+16,y:y0+k*15},g); t.style.fontSize=supporting?'12px':'13px'; t.textContent=Ln; });
      }
      elems[n.id]=g;
      g.addEventListener('click',function(ev){ ev.stopPropagation(); select(n.id); });
      g.addEventListener('keydown',function(ev){ if(ev.key==='Enter'||ev.key===' '){ev.preventDefault(); if(selected===n.id) go(n); else select(n.id);} });
    });
    refreshVisibility();
  }

  function refreshVisibility(){
    nodes.forEach(function(n){ if(elems[n.id]) elems[n.id].style.display=visible(n)?'':'none'; });
    edgeElems.forEach(function(e){
      var a=nodesById[e.a],b=nodesById[e.b];
      e.el.style.display=(a&&b&&visible(a)&&visible(b))?'':'none';
    });
  }

  function go(n){ if(n.external) window.open(n.canonical_url,'_blank','noopener'); else location.href=hrefOf(n); }

  function select(id){
    selected=id;
    Object.keys(elems).forEach(function(k){elems[k].classList.toggle('selected',k===id);});
    var neigh={}; neigh[id]=1;
    rels.forEach(function(r){ if(r.source===id) neigh[r.target]=1; if(r.target===id) neigh[r.source]=1; });
    nodes.forEach(function(n){ if(n.parent_node===id) neigh[n.id]=1; if(n.id===id&&n.parent_node) neigh[n.parent_node]=1; });
    Object.keys(elems).forEach(function(k){ elems[k].classList.toggle('dim',!neigh[k]); });
    edgeElems.forEach(function(e){ e.el.classList.toggle('dim',!(e.a===id||e.b===id)); });
    var n=nodesById[id];
    var relHtml=Object.keys(neigh).filter(function(k){return k!==id&&nodesById[k];}).map(function(k){var m=nodesById[k];return '<li><button type="button" class="map-jump" data-id="'+k+'"><span class="node-id">'+k+'</span>'+m.title+'</button></li>';}).join('');
    detail.innerHTML='<h2><span class="node-id">'+n.id+'</span>'+n.title+'</h2>'+
      (n.publication_status==='under_development'?'<p><span class="badge badge-dev">Under development</span></p>':'')+
      '<p>'+n.description+'</p>'+
      '<p><a class="btn" id="map-open" href="'+hrefOf(n)+'"'+(n.external?' target="_blank" rel="noopener"':'')+'>Open '+(n.external?'external application':'page')+': '+n.title+'</a></p>'+
      (n.publications&&n.publications.length?'<h3>Publications</h3><ul class="related-list">'+n.publications.map(function(pb){
        if(!pb.url) return '<li>'+pb.title+' <span class="badge badge-dev">Forthcoming</span></li>';
        var h=pb.url.indexOf('http')===0&&pb.url.indexOf(document.body.getAttribute('data-base'))!==0?pb.url:pb.url.replace(document.body.getAttribute('data-base'),root);
        return '<li><a href="'+h+'"'+(pb.level==='poster'?' target="_blank" rel="noopener"':'')+'>'+pb.title+'</a></li>';}).join('')+'</ul>':'')+
      (relHtml?'<h3>Connected nodes</h3><ul class="related-list">'+relHtml+'</ul>':'');
    Array.prototype.forEach.call(detail.querySelectorAll('.map-jump'),function(b){ b.style.cssText='font:inherit;font-size:.95rem;padding:.3rem .7rem;border:1px solid #d9dde3;border-radius:999px;background:#fff;cursor:pointer'; b.addEventListener('click',function(){ var k=b.getAttribute('data-id'); select(k); if(elems[k]) elems[k].focus(); }); });
    if(statusEl) statusEl.textContent='Selected '+n.id+' '+n.title+'.';
  }

  // Pan & pinch
  var pointers={}, last=null, moved=false, pinchDist=0;
  svg.addEventListener('pointerdown',function(e){
    try{svg.setPointerCapture&&svg.setPointerCapture(e.pointerId);}catch(err){}
    pointers[e.pointerId]={x:e.clientX,y:e.clientY}; moved=false;
    var ids=Object.keys(pointers);
    if(ids.length===1){ last={x:e.clientX,y:e.clientY}; svg.classList.add('dragging'); }
    if(ids.length===2){ var a=pointers[ids[0]],b=pointers[ids[1]]; pinchDist=Math.hypot(a.x-b.x,a.y-b.y); }
  });
  svg.addEventListener('pointermove',function(e){
    if(!pointers[e.pointerId]) return;
    pointers[e.pointerId]={x:e.clientX,y:e.clientY};
    var ids=Object.keys(pointers);
    var m=svg.getScreenCTM(); var scale=m&&m.a?1/m.a:svg.viewBox.baseVal.width/svg.getBoundingClientRect().width;
    if(ids.length===1&&last){
      var dx=e.clientX-last.x, dy=e.clientY-last.y;
      if(Math.abs(dx)+Math.abs(dy)>3) moved=true;
      view.x+=dx*scale; view.y+=dy*scale; last={x:e.clientX,y:e.clientY}; applyView();
    } else if(ids.length===2){
      var a=pointers[ids[0]],b=pointers[ids[1]]; var d=Math.hypot(a.x-b.x,a.y-b.y);
      if(pinchDist>0){ var c=toSvg((a.x+b.x)/2,(a.y+b.y)/2); zoomAt(d/pinchDist,c.x,c.y); }
      pinchDist=d; moved=true;
    }
  });
  // Double-click (mouse) — handled on the svg because pointer capture retargets events to it
  svg.addEventListener('dblclick',function(ev){
    var t=document.elementFromPoint(ev.clientX,ev.clientY);
    var g=t&&t.closest?t.closest('.map-node'):null;
    if(g && nodesById[g.getAttribute('data-id')]){ ev.preventDefault(); go(nodesById[g.getAttribute('data-id')]); }
  });
  // Double-tap detection for touch (browsers do not reliably fire dblclick on touch)
  var lastTap={t:0,id:null,x:0,y:0};
  svg.addEventListener('pointerup',function(e){
    if(e.pointerType!=='touch' || moved) return;
    var g=e.target.closest?e.target.closest('.map-node'):null; if(!g) return;
    var id=g.getAttribute('data-id'), now=Date.now();
    if(lastTap.id===id && now-lastTap.t<400 && Math.hypot(e.clientX-lastTap.x,e.clientY-lastTap.y)<30){ lastTap={t:0,id:null,x:0,y:0}; if(nodesById[id]) go(nodesById[id]); }
    else lastTap={t:now,id:id,x:e.clientX,y:e.clientY};
  });
  // Pointer capture retargets the click to the <svg>, so selection is handled on pointerup when the pointer did not move.
  svg.addEventListener('pointerup',function(e){
    if(moved || Object.keys(pointers).length>1) return;
    var t=document.elementFromPoint(e.clientX,e.clientY);
    var g=t&&t.closest?t.closest('.map-node'):null;
    if(g && nodesById[g.getAttribute('data-id')]) select(g.getAttribute('data-id'));
  });
  function up(e){ delete pointers[e.pointerId]; last=null; svg.classList.remove('dragging'); if(Object.keys(pointers).length<2) pinchDist=0; }
  svg.addEventListener('pointerup',up); svg.addEventListener('pointercancel',up);
  svg.addEventListener('click',function(e){ if(!moved && e.target===svg || (!moved && e.target.id==='viewport')) clearSel(); });
  svg.addEventListener('wheel',function(e){ e.preventDefault(); var c=toSvg(e.clientX,e.clientY); zoomAt(e.deltaY<0?1.15:1/1.15,c.x,c.y); },{passive:false});
  svg.addEventListener('keydown',function(e){
    var step=40;
    if(e.target!==svg) return;
    if(e.key==='ArrowLeft'){view.x+=step;} else if(e.key==='ArrowRight'){view.x-=step;} else if(e.key==='ArrowUp'){view.y+=step;} else if(e.key==='ArrowDown'){view.y-=step;}
    else if(e.key==='+'||e.key==='='){zoomAt(1.2,W/2,H/2);return;} else if(e.key==='-'){zoomAt(1/1.2,W/2,H/2);return;} else if(e.key==='0'){reset();return;} else return;
    e.preventDefault(); applyView();
  });
  function clearSel(){ selected=null; Object.keys(elems).forEach(function(k){elems[k].classList.remove('selected','dim');}); edgeElems.forEach(function(e){e.el.classList.remove('dim');}); }
  function reset(){ fit(); clearSel(); detail.innerHTML='<p>Select a node on the map to see its details and a link to its page. Double-click or double-tap a node to open its page directly.</p>'; if(statusEl) statusEl.textContent='Map view reset.'; }

  function bind(id,fn){ var b=document.getElementById(id); if(b) b.addEventListener('click',fn); }
  bind('map-zoom-in',function(){zoomAt(1.25,W/2,H/2);});
  bind('map-zoom-out',function(){zoomAt(0.8,W/2,H/2);});
  bind('map-reset',reset);
  Array.prototype.forEach.call(document.querySelectorAll('input[data-filter]'),function(i){
    i.addEventListener('change',function(){ filters[i.getAttribute('data-filter')]=i.checked; refreshVisibility(); });
  });
  var sel=document.getElementById('map-filter-select');
  if(sel) sel.addEventListener('change',function(){
    var v=sel.value; filters.mental=(v==='all'||v==='mental'); filters.physical=(v==='all'||v==='physical'); filters.supporting=(v==='all'||v==='supporting');
    if(v==='mental'||v==='physical') filters.supporting=true; // keep supporting context for a branch
    refreshVisibility();
  });

  
  svg.setAttribute('tabindex','0');
  var lastNarrow=null, rtimer=null;
  window.addEventListener('resize',function(){ clearTimeout(rtimer); rtimer=setTimeout(function(){
    var narrow=(svg.getBoundingClientRect().width||1000)<640;
    if(lastNarrow!==null && narrow!==lastNarrow && nodes.length){ layout(); svg.setAttribute('viewBox','0 0 '+W+' '+H); draw(); fit(); }
    lastNarrow=narrow; },200); });
  Promise.all([fetch(root+'data/nodes.json').then(function(r){return r.json();}),fetch(root+'data/relationships.json').then(function(r){return r.json();})])
    .then(function(res){
      nodes=res[0].nodes.filter(function(n){return ['root','primary_branch','supporting_collection','capability_module','supporting_knowledge','application'].indexOf(n.node_type)>=0;});
      nodes.forEach(function(n){nodesById[n.id]=n;});
      rels=res[1].relationships;
      layout(); lastNarrow=(svg.getBoundingClientRect().width||1000)<640; svg.setAttribute('viewBox','0 0 '+W+' '+H); draw(); fit();
      if(statusEl) statusEl.textContent='Map loaded: '+nodes.filter(function(n){return n.node_type==='capability_module';}).length+' capability modules and '+nodes.filter(function(n){return n.node_type==='supporting_knowledge';}).length+' supporting knowledge nodes.';
    })
    .catch(function(){ if(statusEl) statusEl.textContent='The interactive map could not load its data. Please use the text index below.'; });
})();
