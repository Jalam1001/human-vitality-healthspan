/* Shared site behaviour: mobile menu, header search, optional heading anchors. No dependencies. */
(function(){
  document.documentElement.classList.add('js');
  var toggle=document.querySelector('.nav-toggle');
  var nav=document.getElementById('primary-nav');
  if(toggle&&nav){
    var mq=window.matchMedia('(max-width: 59.99rem)');
    function sync(){ if(mq.matches){nav.setAttribute('data-collapsed','true');toggle.setAttribute('aria-expanded','false');} else {nav.removeAttribute('data-collapsed');toggle.setAttribute('aria-expanded','true');} }
    sync();
    if(mq.addEventListener) mq.addEventListener('change',sync);
    toggle.addEventListener('click',function(){
      var open=nav.getAttribute('data-collapsed')==='true';
      nav.setAttribute('data-collapsed',open?'false':'true');
      toggle.setAttribute('aria-expanded',open?'true':'false');
    });
  }
  // Mobile TOC: collapse by default on small screens
  var toc=document.querySelector('.toc details');
  if(toc){ var small=window.matchMedia('(max-width: 63.99rem)'); function t(){toc.open=!small.matches;} t(); if(small.addEventListener) small.addEventListener('change',t);}
})();
