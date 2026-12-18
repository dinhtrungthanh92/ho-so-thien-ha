/* Hồ Sơ Thiên Hà — nền sao, hiện dần khi cuộn, thanh tiến độ đọc */
(function(){
  var d=document, root=d.documentElement;
  root.classList.add('js');
  var reduce=window.matchMedia&&matchMedia('(prefers-reduced-motion: reduce)').matches;

  /* starfield */
  var c=d.createElement('canvas'); c.id='stars'; c.setAttribute('aria-hidden','true');
  d.body.insertBefore(c,d.body.firstChild);
  var x=c.getContext('2d'), W,H,dpr,stars=[],shoot=null,last=0,nextShoot=performance.now()+4000;
  function size(){
    dpr=Math.min(window.devicePixelRatio||1,2); W=innerWidth; H=innerHeight;
    c.width=W*dpr; c.height=H*dpr; x.setTransform(dpr,0,0,dpr,0,0);
    var n=Math.min(260,Math.round(W*H/7000)); stars=[];
    for(var i=0;i<n;i++){var z=Math.random();stars.push({x:Math.random()*W,y:Math.random()*H,r:.3+z*1.3,z:z,p:Math.random()*6.28,s:.4+Math.random()*1.4,
      h:Math.random()<.12?'255,226,170':(Math.random()<.25?'180,215,255':'255,255,255')});}
  }
  function draw(t){
    x.clearRect(0,0,W,H);
    var sy=window.scrollY||0;
    for(var i=0;i<stars.length;i++){var s=stars[i];
      var a=reduce?.7:.45+.55*Math.sin(s.p+t/1000*s.s);
      var y=((s.y-sy*s.z*.15)%H+H)%H;
      x.beginPath(); x.fillStyle='rgba('+s.h+','+(a*(.35+s.z*.65)).toFixed(3)+')';
      x.arc(s.x,y,s.r,0,6.283); x.fill();
      if(s.r>1.35){x.fillStyle='rgba('+s.h+','+(a*.12).toFixed(3)+')';x.beginPath();x.arc(s.x,y,s.r*3.2,0,6.283);x.fill();}
    }
    if(!reduce){
      if(!shoot&&t>nextShoot){shoot={x:Math.random()*W*.7+W*.2,y:Math.random()*H*.35,l:0,v:9+Math.random()*6};}
      if(shoot){shoot.l+=1; var k=shoot.l, sx=shoot.x-k*shoot.v, sy2=shoot.y+k*shoot.v*.45;
        var g=x.createLinearGradient(sx,sy2,sx+90,sy2-40); g.addColorStop(0,'rgba(255,255,255,.9)'); g.addColorStop(1,'rgba(255,255,255,0)');
        x.strokeStyle=g; x.lineWidth=1.4; x.beginPath(); x.moveTo(sx,sy2); x.lineTo(sx+90,sy2-40); x.stroke();
        if(k>60){shoot=null; nextShoot=t+6000+Math.random()*9000;}}
    }
  }
  function loop(t){ if(!d.hidden&&t-last>33){draw(t);last=t;} requestAnimationFrame(loop); }
  size(); addEventListener('resize',size);
  if(reduce) draw(0); else requestAnimationFrame(loop);

  /* reveal on scroll */
  var els=d.querySelectorAll('.scard,.card,.kylist li,.toc-sec,.s-item,.yt-band,h2.sec,.series-hero');
  if('IntersectionObserver' in window){
    var io=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){e.target.classList.add('in');io.unobserve(e.target);}})},{rootMargin:'0px 0px -8% 0px'});
    els.forEach(function(el,i){el.classList.add('reveal');el.style.setProperty('--d',(i%4)*0.07+'s');io.observe(el);});
  }

  /* reading progress on articles */
  var sheet=d.querySelector('.sheet');
  if(sheet){var bar=d.createElement('div');bar.className='read-progress';d.body.appendChild(bar);
    var upd=function(){var r=sheet.getBoundingClientRect(),h=r.height-innerHeight;bar.style.width=Math.max(0,Math.min(1,-r.top/(h>0?h:1)))*100+'%';};
    addEventListener('scroll',upd,{passive:true});upd();}
})();
