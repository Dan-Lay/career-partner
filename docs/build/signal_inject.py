# career-partner: adds a visible "signal" dot travelling along every edge.
# Runs only in Live; Still (button) pauses and hides it. Idempotent.
import sys
p=sys.argv[1];t=open(p).read()
MARK='<!-- career-partner-signal -->'
if MARK in t: print('already'); sys.exit()
snippet=MARK+r'''
<style>
  .diagram-container svg [data-animate="node"],.diagram-container svg [data-animate="node"] *{animation:none!important;}
  .cp-signal{pointer-events:none;fill:#10b981;opacity:.85;}
  .cp-signal.cp-rule{fill:#e11d48;}
  .cp-signal.cp-muted{fill:#64748b;}
  html[data-theme="dark"] .cp-signal.cp-muted{fill:#cbd5e1;}
  html[data-motion="still"] .cp-signal,
  html[data-motion-owner] .cp-signal,
  html[data-embed] .cp-signal{display:none;}
</style>
<script>
(function(){
  var NS='http://www.w3.org/2000/svg';
  function init(){
    var svg=document.querySelector('.diagram-container svg');
    if(!svg) return;
    var edges=svg.querySelectorAll('path[data-edge-id]');
    var layer=document.createElementNS(NS,'g');layer.setAttribute('class','cp-signal-layer');layer.setAttribute('aria-hidden','true');
    Array.prototype.forEach.call(edges,function(path,i){
      if(!path.id) path.id='cp-edge-'+path.getAttribute('data-edge-id');
      var len=path.getTotalLength?path.getTotalLength():150;
      var dur=Math.max(3.5,len/40);
      var c=document.createElementNS(NS,'circle');
      var cls=path.getAttribute('class')||'';
      c.setAttribute('r','2.4');
      c.setAttribute('class','cp-signal'+(/security|danger|rule|rose/.test(cls)||path.getAttribute('stroke-dasharray')?' cp-rule':(/muted|default/.test(cls)?' cp-muted':'')));
      var m=document.createElementNS(NS,'animateMotion');
      m.setAttribute('dur',dur.toFixed(2)+'s');m.setAttribute('repeatCount','indefinite');
      m.setAttribute('begin',(-((i*0.9)%dur)).toFixed(2)+'s');m.setAttribute('rotate','auto');
      var mp=document.createElementNS(NS,'mpath');mp.setAttribute('href','#'+path.id);
      mp.setAttributeNS('http://www.w3.org/1999/xlink','xlink:href','#'+path.id);
      m.appendChild(mp);c.appendChild(m);layer.appendChild(c);
    });
    svg.appendChild(layer);
    var html=document.documentElement;
    function sync(){
      var off=html.getAttribute('data-motion')==='still'||html.hasAttribute('data-motion-owner');
      if(svg.pauseAnimations){ off?svg.pauseAnimations():svg.unpauseAnimations(); }
    }
    new MutationObserver(sync).observe(html,{attributes:true,attributeFilter:['data-motion','data-motion-owner']});
    sync();
  }
  if(document.readyState==='loading') document.addEventListener('DOMContentLoaded',init); else init();
})();
</script>
'''
i=t.rfind('</body>'); assert i>0
t=t[:i]+snippet+t[i:]
open(p,'w').write(t);print('injected')
