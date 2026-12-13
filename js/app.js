/* Toronjita Gifts — interacción */
(() => {
  const $ = (s, c = document) => c.querySelector(s);
  const $$ = (s, c = document) => [...c.querySelectorAll(s)];
  const reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;
  const fino = matchMedia('(hover:hover) and (pointer:fine)').matches;
  const WA = document.body.dataset.wa;

  /* ---- Telón de entrada / salida ---- */
  const telon = $('.telon');
  if (telon && sessionStorage.getItem('tg-telon')) {
    telon.classList.add('entra');
    requestAnimationFrame(() => requestAnimationFrame(() => { telon.classList.remove('entra'); telon.classList.add('sale'); }));
    sessionStorage.removeItem('tg-telon');
  }
  document.addEventListener('click', e => {
    const a = e.target.closest('a');
    if (!a || !telon || reduce || !fino) return;
    const href = a.getAttribute('href') || '';
    if (a.target === '_blank' || e.metaKey || e.ctrlKey || e.shiftKey || !/\.html(#.*)?$/.test(href) || href.startsWith('http')) return;
    if (href.split('#')[0] === location.pathname.split('/').pop() && href.includes('#')) return;
    e.preventDefault();
    telon.style.setProperty('--tx', e.clientX + 'px');
    telon.style.setProperty('--ty', e.clientY + 'px');
    telon.classList.remove('sale');
    telon.classList.add('cubre');
    sessionStorage.setItem('tg-telon', '1');
    setTimeout(() => { location.href = href; }, 620);
  });
  addEventListener('pageshow', e => { if (e.persisted && telon) { telon.classList.remove('cubre'); telon.classList.add('sale'); } });
  addEventListener('load', () => document.body.classList.add('cargado'));

  /* ---- Cabecera que se esconde al bajar (solo en escritorio) y estados de scroll, 1 vez por fotograma ---- */
  const cab = $('.cab');
  let ultY = scrollY, tick = false;
  const alScroll = () => {
    tick = false;
    const y = scrollY, bc = document.body.classList;
    const s1 = y > 40, s2 = y > 900;
    if (bc.contains('scrolled') !== s1) bc.toggle('scrolled', s1);
    if (bc.contains('scrolled-lejos') !== s2) bc.toggle('scrolled-lejos', s2);
    const s3 = y > 300; if (bc.contains('wa-on') !== s3) bc.toggle('wa-on', s3);
    if (cab && !bc.contains('menu-abierto')) {
      const d = y - ultY, um = fino ? 2 : 8;
      if (d > um && y > 160) { cab.classList.add('oculta'); bc.add('cab-fuera'); }
      else if (d < -um || y < 80) { cab.classList.remove('oculta'); bc.remove('cab-fuera'); }
    }
    if (Math.abs(y - ultY) > (fino ? 2 : 8)) ultY = y;
  };
  addEventListener('scroll', () => { if (!tick) { tick = true; requestAnimationFrame(alScroll); } }, { passive: true });

  /* ---- Mega menú ---- */
  $$('.desp').forEach(d => {
    const b = $('button', d);
    let t;
    const abrir = v => { d.classList.toggle('abierto', v); b.setAttribute('aria-expanded', v); };
    b.addEventListener('click', () => abrir(!d.classList.contains('abierto')));
    if (fino) {
      d.addEventListener('mouseenter', () => { clearTimeout(t); abrir(true); });
      d.addEventListener('mouseleave', () => { t = setTimeout(() => abrir(false), 220); });
    }
    document.addEventListener('keydown', e => { if (e.key === 'Escape') abrir(false); });
  });

  /* ---- Menú móvil ---- */
  const burger = $('.burger');
  burger?.addEventListener('click', () => {
    const v = !document.body.classList.contains('menu-abierto');
    document.body.classList.toggle('menu-abierto', v);
    burger.setAttribute('aria-expanded', v);
  });
  $$('.movil a').forEach(a => a.addEventListener('click', () => document.body.classList.remove('menu-abierto')));

  /* ---- Revelado ---- */
  const io = new IntersectionObserver(es => es.forEach(en => {
    if (en.isIntersecting) { en.target.classList.add('visible'); io.unobserve(en.target); }
  }), { threshold: .06, rootMargin: '0px 0px -30px 0px' });
  $$('.rv').forEach(el => io.observe(el));

  /* ---- Texto que se "lee" con el scroll ---- */
  $$('.texto-lee').forEach(el => {
    const ps = $$('.p', el);
    const upd = () => {
      const r = el.getBoundingClientRect();
      const prog = Math.min(1, Math.max(0, (innerHeight * .85 - r.top) / (r.height + innerHeight * .35)));
      const n = Math.round(prog * ps.length);
      ps.forEach((p, i) => p.classList.toggle('on', i < n));
    };
    let tk = false; addEventListener('scroll', () => { if (!tk) { tk = true; requestAnimationFrame(() => { tk = false; upd(); }); } }, { passive: true }); upd();
  });

  /* ---- Contadores ---- */
  const ioC = new IntersectionObserver(es => es.forEach(en => {
    if (!en.isIntersecting) return;
    const el = en.target, fin = parseFloat(el.dataset.n), dec = (el.dataset.n.split('.')[1] || '').length;
    const pre = el.dataset.pre || '', suf = el.dataset.suf || '';
    const t0 = performance.now(), dur = 1600;
    const paso = t => {
      const k = Math.min(1, (t - t0) / dur), v = fin * (1 - Math.pow(1 - k, 3));
      el.textContent = pre + v.toFixed(dec).replace('.', ',').replace(/\B(?=(\d{3})+(?!\d))/g, '.') + suf;
      if (k < 1) requestAnimationFrame(paso);
    };
    requestAnimationFrame(paso); ioC.unobserve(el);
  }), { threshold: .6 });
  $$('[data-n]').forEach(el => ioC.observe(el));

  /* ---- Intro de entrada (solo portada, una vez por sesión) ---- */
  const hero = $('[data-hero]');
  const intro = $('.intro');
  const arrancarHero = () => hero && hero.classList.add('listo');
  if (intro && document.documentElement.classList.contains('con-intro')) {
    const fin = () => {
      intro.classList.add('fin');
      document.documentElement.classList.add('intro-lista');
      setTimeout(arrancarHero, 250);
      setTimeout(() => { intro.style.display = 'none'; }, 1100);
    };
    setTimeout(fin, 2300);
    intro.addEventListener('click', fin, { once: true });
  } else {
    if (intro) intro.style.display = 'none';
    requestAnimationFrame(() => setTimeout(arrancarHero, 80));
  }

  /* ---- Hero de cine: pase de fotos con Ken Burns ---- */
  if (hero) {
    const slides = $$('.slide', hero), dots = $$('.hero-dots button', hero), nombre = $('.hn-txt', hero);
    let k = 0, t;
    const ir = i => {
      k = (i + slides.length) % slides.length;
      slides.forEach((s, j) => s.classList.toggle('activa', j === k));
      dots.forEach((d, j) => { d.classList.remove('on'); if (j === k) { void d.offsetWidth; d.classList.add('on'); } });
      if (nombre && slides[k].dataset.nombre) { nombre.style.opacity = 0; setTimeout(() => { nombre.textContent = slides[k].dataset.nombre; nombre.style.opacity = 1; }, 300); }
      clearTimeout(t);
      if (!reduce && slides.length > 1) t = setTimeout(() => ir(k + 1), 6500);
    };
    dots.forEach((d, j) => d.addEventListener('click', () => ir(j)));
    if (slides.length) ir(0);
    const capa = $('.slides', hero);
    if (!reduce && fino && capa) addEventListener('scroll', () => {
      const y = scrollY;
      if (y < innerHeight) capa.style.transform = `translateY(${y * .25}px)`;
    }, { passive: true });
  }

  /* ---- Paralaje de fondos de cierre y cabeceras interiores ---- */
  if (!reduce && fino) {
    const par = $$('.cierre-bg, .sh-bg');
    addEventListener('scroll', () => par.forEach(el => {
      const r = el.parentElement.getBoundingClientRect();
      if (r.bottom < 0 || r.top > innerHeight) return;
      el.style.transform = `translateY(${r.top * -.12}px)`;
    }), { passive: true });
  }

  /* ---- Botón volver arriba ---- */
  $('.fab.arriba')?.addEventListener('click', () => scrollTo({ top: 0, behavior: reduce ? 'auto' : 'smooth' }));

  /* ---- Scroll horizontal "Momentos" ---- */
  const horiz = $('.horiz');
  if (horiz && innerWidth > 900 && !reduce) {
    const pista = $('.horiz-pista', horiz), barra = $('.barra-prog i', horiz);
    const medir = () => { horiz.style.height = (pista.scrollWidth - innerWidth + innerHeight + 200) + 'px'; };
    const mover = () => {
      const r = horiz.getBoundingClientRect(), total = horiz.offsetHeight - innerHeight;
      const k = Math.min(1, Math.max(0, -r.top / total));
      pista.style.transform = `translateX(${-k * (pista.scrollWidth - innerWidth + 80)}px)`;
      if (barra) barra.style.width = (k * 100) + '%';
    };
    medir(); mover();
    addEventListener('resize', () => { medir(); mover(); });
    addEventListener('scroll', mover, { passive: true });
  }

  /* ---- Tarjetas con inclinación 3D ---- */
  if (fino && !reduce) $$('.tilt').forEach(c => {
    c.addEventListener('mousemove', e => {
      const r = c.getBoundingClientRect(), x = (e.clientX - r.left) / r.width - .5, y = (e.clientY - r.top) / r.height - .5;
      c.style.transform = `perspective(900px) rotateY(${x * 8}deg) rotateX(${-y * 8}deg) translateY(-4px)`;
    });
    c.addEventListener('mouseleave', () => { c.style.transform = ''; });
  });

  /* ---- Botones magnéticos ---- */
  if (fino && !reduce) $$('.btn').forEach(b => {
    b.addEventListener('mousemove', e => {
      const r = b.getBoundingClientRect(), x = e.clientX - r.left, y = e.clientY - r.top;
      b.style.setProperty('--mx', x + 'px'); b.style.setProperty('--my', y + 'px');
      b.style.transform = `translate(${(x - r.width / 2) * .15}px,${(y - r.height / 2) * .25 - 3}px)`;
    });
    b.addEventListener('mouseleave', () => { b.style.transform = ''; });
  });

  /* ---- Cursor propio ---- */
  const cur = $('.cursor');
  if (cur && fino && !reduce) {
    let x = innerWidth / 2, y = innerHeight / 2, cx = x, cy = y;
    addEventListener('mousemove', e => { x = e.clientX; y = e.clientY; });
    const loop = () => { cx += (x - cx) * .2; cy += (y - cy) * .2; cur.style.transform = `translate(${cx}px,${cy}px) translate(-50%,-50%)`; requestAnimationFrame(loop); };
    loop();
    document.addEventListener('mouseover', e => {
      const t = e.target.closest('[data-cursor]');
      cur.classList.toggle('grande', !!t);
      $('span', cur).textContent = t ? t.dataset.cursor : '';
    });
  } else cur?.remove();

  /* ---- Galería con visor ---- */
  const visor = $('.visor');
  if (visor) {
    const img = $('img', visor), cont = $('.cont-v', visor);
    let lista = [], i = 0;
    const ver = k => { i = (k + lista.length) % lista.length; img.src = lista[i].dataset.full; img.alt = lista[i].querySelector('img').alt; cont.textContent = (i + 1) + ' / ' + lista.length; };
    $$('.galeria').forEach(g => $$('button', g).forEach((b, k) => b.addEventListener('click', () => {
      lista = $$('button', g); ver(k); visor.classList.add('abierto'); $('.cerrar-v', visor).focus();
    })));
    const cerrar = () => visor.classList.remove('abierto');
    $('.cerrar-v', visor).addEventListener('click', cerrar);
    $('.ant', visor).addEventListener('click', () => ver(i - 1));
    $('.sig', visor).addEventListener('click', () => ver(i + 1));
    visor.addEventListener('click', e => { if (e.target === visor) cerrar(); });
    document.addEventListener('keydown', e => {
      if (!visor.classList.contains('abierto')) return;
      if (e.key === 'Escape') cerrar(); if (e.key === 'ArrowLeft') ver(i - 1); if (e.key === 'ArrowRight') ver(i + 1);
    });
    let sx = 0;
    visor.addEventListener('touchstart', e => { sx = e.touches[0].clientX; }, { passive: true });
    visor.addEventListener('touchend', e => { const d = e.changedTouches[0].clientX - sx; if (Math.abs(d) > 50) ver(i + (d < 0 ? 1 : -1)); });
  }

  /* ---- FAQ suave ---- */
  $$('.faq details').forEach(d => {
    const s = $('summary', d), r = $('.resp', d);
    s.addEventListener('click', e => {
      if (reduce) return;
      e.preventDefault();
      if (d.open) {
        r.animate([{ height: r.offsetHeight + 'px', opacity: 1 }, { height: '0px', opacity: 0 }], { duration: 320, easing: 'ease' }).onfinish = () => d.open = false;
      } else {
        d.open = true;
        const h = r.offsetHeight;
        r.animate([{ height: '0px', opacity: 0 }, { height: h + 'px', opacity: 1 }], { duration: 380, easing: 'cubic-bezier(.22,1,.36,1)' });
      }
    });
  });

  /* ---- Sub-navegación activa ---- */
  const sub = $$('.sub-nav a');
  if (sub.length) {
    const secs = sub.map(a => $(a.getAttribute('href'))).filter(Boolean);
    let ts = false;
    const marcar = () => {
      ts = false;
      let k = 0;
      secs.forEach((s, i) => { if (s.getBoundingClientRect().top < innerHeight * .4) k = i; });
      sub.forEach((a, i) => a.classList.toggle('activo', i === k));
    };
    addEventListener('scroll', () => { if (!ts) { ts = true; requestAnimationFrame(marcar); } }, { passive: true });
  }

  /* ---- Arma tu sorpresa → WhatsApp ---- */
  const form = $('#armar');
  if (form) {
    const tk = $('.ticket ul'), btn = $('#armar-enviar');
    const params = new URLSearchParams(location.search);
    if (params.get('servicio')) {
      const inp = form.querySelector(`input[name="que"][value="${params.get('servicio')}"]`);
      if (inp) inp.checked = true;
    }
    const val = n => $$(`[name="${n}"]:checked`, form).map(i => i.value);
    const txt = n => (form.elements[n]?.value || '').trim();
    const fila = (k, v) => `<li><span>${k}</span><b>${v || '<span class="vacio">—</span>'}</b></li>`;
    const pintar = () => {
      const fecha = txt('fecha') ? new Date(txt('fecha') + 'T12:00').toLocaleDateString('es-ES', { day: 'numeric', month: 'long' }) : '';
      tk.innerHTML = fila('Ocasión', val('ocasion').join(', ')) + fila('Quiero', val('que').map(v => form.querySelector(`[value="${v}"]`).dataset.n).join(', ')) +
        fila('Para', txt('para')) + fila('Fecha', fecha) + fila('Entrega', val('entrega').join('')) + fila('Colores', txt('colores'));
    };
    form.addEventListener('input', pintar); form.addEventListener('change', pintar); pintar();
    btn.addEventListener('click', e => {
      e.preventDefault();
      const fecha = txt('fecha') ? new Date(txt('fecha') + 'T12:00').toLocaleDateString('es-ES', { weekday: 'long', day: 'numeric', month: 'long' }) : '';
      const l = ['¡Hola Toronjita! 🍊 Quiero preparar una sorpresa:'];
      if (val('ocasion').length) l.push('🎉 Ocasión: ' + val('ocasion').join(', '));
      if (val('que').length) l.push('🎁 Me interesa: ' + val('que').map(v => form.querySelector(`[value="${v}"]`).dataset.n).join(', '));
      if (txt('para')) l.push('💝 Es para: ' + txt('para'));
      if (fecha) l.push('📅 Fecha: ' + fecha);
      if (val('entrega').length) l.push('🚗 Entrega: ' + val('entrega').join(''));
      if (txt('colores')) l.push('🎨 Colores / temática: ' + txt('colores'));
      if (txt('idea')) l.push('✨ Mi idea: ' + txt('idea'));
      if (txt('nombre')) l.push('— ' + txt('nombre'));
      open('https://wa.me/' + WA + '?text=' + encodeURIComponent(l.join('\n')), '_blank', 'noopener');
    });
  }

  /* ---- Formulario de contacto → WhatsApp o email ---- */
  const fc = $('#form-contacto');
  if (fc) {
    const params = new URLSearchParams(location.search);
    if (params.get('servicio') && fc.elements.servicio) fc.elements.servicio.value = params.get('servicio');
    fc.addEventListener('submit', e => {
      e.preventDefault();
      const f = fc.elements, via = e.submitter?.value || 'wa';
      const l = [`¡Hola Toronjita! Soy ${f.nombre.value.trim() || '…'}.`, `Me interesa: ${f.servicio.options[f.servicio.selectedIndex].text}.`];
      if (f.fecha.value) l.push('Fecha: ' + new Date(f.fecha.value + 'T12:00').toLocaleDateString('es-ES', { day: 'numeric', month: 'long', year: 'numeric' }) + '.');
      if (f.lugar.value.trim()) l.push('Lugar / entrega: ' + f.lugar.value.trim() + '.');
      if (f.mensaje.value.trim()) l.push(f.mensaje.value.trim());
      if (f.tel.value.trim()) l.push('Mi teléfono: ' + f.tel.value.trim());
      const t = l.join('\n');
      if (via === 'mail') location.href = 'mailto:' + document.body.dataset.mail + '?subject=' + encodeURIComponent('Presupuesto · ' + f.servicio.options[f.servicio.selectedIndex].text) + '&body=' + encodeURIComponent(t);
      else open('https://wa.me/' + WA + '?text=' + encodeURIComponent(t), '_blank', 'noopener');
    });
  }

  /* ---- Bocadillo de WhatsApp ---- */
  const boc = $('.bocadillo');
  if (boc && !sessionStorage.getItem('tg-boc')) {
    setTimeout(() => boc.classList.add('ver'), 9000);
    setTimeout(() => boc.classList.remove('ver'), 22000);
    $('.x', boc)?.addEventListener('click', () => { boc.classList.remove('ver'); sessionStorage.setItem('tg-boc', '1'); });
  }

  /* ---- Logotipo gigante del pie que se ilumina ---- */
  const gig = $('.pie-gigante');
  if (gig && fino) gig.addEventListener('mousemove', e => {
    const r = gig.getBoundingClientRect();
    gig.style.setProperty('--gx', ((e.clientX - r.left) / r.width * 100) + '%');
    gig.style.setProperty('--gy', ((e.clientY - r.top) / r.height * 100) + '%');
  });

  /* ---- Temporada actual en el calendario ---- */
  const temps = $$('.temp[data-meses]');
  if (temps.length) {
    const m = new Date().getMonth() + 1;
    let hecho = false;
    temps.forEach(t => {
      if (!hecho && t.dataset.meses.split(',').map(Number).includes(m)) { t.classList.add('ahora'); $('.estado', t).textContent = '¡Reservas abiertas!'; hecho = true; }
    });
  }

  /* ---- Pomelo interactivo: los gajos se iluminan y el panel muestra el servicio ---- */
  $$('.rueda').forEach(rueda => {
    const wrap = rueda.closest('.rueda-wrap') || rueda.parentElement;
    const gajos = $$('.gajo-s', rueda), cards = $$('.r-card', wrap), puntos = $$('.r-puntos i', wrap), chips = $$('.r-chip', wrap);
    if (!gajos.length) return;
    let act = 0, fijo = false, auto, pausa;
    const activar = i => {
      act = (i + gajos.length) % gajos.length;
      rueda.classList.add('con-activo');
      gajos.forEach((g, k) => {
        const on = k === act;
        g.classList.toggle('activo', on); g.setAttribute('aria-pressed', on);
        g.style.transform = on ? `translate(${g.dataset.dx}px,${g.dataset.dy}px)` : '';
      });
      cards.forEach((c, k) => c.classList.toggle('activo', k === act));
      puntos.forEach((p, k) => p.classList.toggle('on', k === act));
      chips.forEach((c, k) => { c.classList.toggle('on', k === act); c.setAttribute('aria-pressed', k === act); });
    };
    const arrancar = () => { clearInterval(auto); if (!reduce && !fijo) auto = setInterval(() => activar(act + 1), 3800); };
    const parar = () => { clearInterval(auto); clearTimeout(pausa); };
    gajos.forEach((g, i) => {
      g.addEventListener('mouseenter', () => { if (fino) { parar(); activar(i); } });
      g.addEventListener('mouseleave', () => { if (fino && !fijo) pausa = setTimeout(arrancar, 2500); });
      g.addEventListener('click', () => { if ((!fino || innerWidth <= 980) && g.dataset.href) { location.href = g.dataset.href; return; } fijo = true; parar(); activar(i); });
      g.addEventListener('keydown', e => { if (e.key === 'Enter' || e.key === ' ') { e.preventDefault(); fijo = true; parar(); activar(i); } });
      g.addEventListener('focus', () => { parar(); activar(i); });
    });
    chips.forEach((c, i) => c.addEventListener('click', () => { fijo = true; parar(); activar(i); }));
    puntos.forEach((p, i) => p.addEventListener('click', () => { fijo = true; parar(); activar(i); }));
    $$('.r-prev, .r-next', wrap).forEach(b => b.addEventListener('click', () => { fijo = true; parar(); activar(act + (b.classList.contains('r-next') ? 1 : -1)); }));
    activar(0);
    new IntersectionObserver(es => es.forEach(en => en.isIntersecting ? arrancar() : parar()), { threshold: .3 }).observe(rueda);
  });

  /* ---- Teléfono con vídeo (play con sonido) ---- */
  $$('.tlf-video').forEach(t => {
    const btn = $('.tlf-play', t), pant = $('.tlf-pantalla', t);
    btn.addEventListener('click', () => {
      $$('.tlf-video video').forEach(v => v.pause());
      t.classList.add('reproduciendo');
      if (t.dataset.src) {
        const v = document.createElement('video');
        v.src = t.dataset.src; v.controls = true; v.playsInline = true; v.autoplay = true;
        pant.replaceChildren(v); v.play().catch(() => {});
      } else {
        const f = document.createElement('iframe');
        f.src = `https://www.instagram.com/reel/${t.dataset.reel}/embed/`;
        f.allow = 'autoplay; encrypted-media; fullscreen'; f.title = 'Vídeo de Toronjita Gifts';
        f.setAttribute('scrolling', 'no');
        pant.replaceChildren(f);
      }
    });
  });

  /* ---- Portada D: el centro del pomelo dice el gajo ---- */
  const pom = $('.hd-pomelo');
  if (pom) {
    const ci = $('.hdc-i', pom), cn = $('.hdc-n', pom);
    $$('.gf', pom).forEach(g => {
      const on = () => { ci.textContent = g.dataset.i; cn.textContent = g.dataset.nombre; };
      g.addEventListener('mouseenter', on); g.addEventListener('focus', on);
      g.addEventListener('mouseleave', () => { ci.textContent = '08'; cn.textContent = 'servicios'; });
    });
  }


  /* ---- v2.2 · Imágenes perezosas con fundido ---- */
  $$('img[loading="lazy"]').forEach(im => {
    if (im.complete && im.naturalWidth) im.classList.add('ok');
    else { im.addEventListener('load', () => im.classList.add('ok'), { once: true }); im.addEventListener('error', () => im.classList.add('ok'), { once: true }); }
  });

  /* ---- Titulares palabra a palabra ---- */
  if (!reduce) $$('.h2, .sh-h1').forEach(h => {
    let k = 0;
    const partir = nodo => {
      [...nodo.childNodes].forEach(n => {
        if (n.nodeType === 3) {
          const frag = document.createDocumentFragment();
          n.textContent.split(/(\s+)/).forEach(t => {
            if (!t) return;
            if (/^\s+$/.test(t)) { frag.append(' '); return; }
            const w = document.createElement('span'); w.className = 'w';
            const i = document.createElement('span'); i.textContent = t; i.style.setProperty('--k', k++);
            w.append(i); frag.append(w);
          });
          n.replaceWith(frag);
        } else if (n.nodeType === 1 && n.tagName === 'EM') {
          const w = document.createElement('span'); w.className = 'w';
          const i = document.createElement('span'); i.style.setProperty('--k', k++);
          n.replaceWith(w); i.append(n); w.append(i);
        } else if (n.nodeType === 1 && n.tagName !== 'BR') partir(n);
      });
    };
    partir(h);
    if (!h.closest('.rv') && !h.closest('[data-hero]') && !h.closest('.s-hero')) {
      h.classList.add('rv');
    }
  });
  const ioH = new IntersectionObserver(es => es.forEach(e => { if (e.isIntersecting) { e.target.classList.add('visible'); ioH.unobserve(e.target); } }), { threshold: .2 });
  $$('.h2.rv:not(.visible), .sh-h1').forEach(h => ioH.observe(h));

  /* ---- Globos con paralaje de ratón ---- */
  const gls = $$('.globo');
  if (gls.length && fino && !reduce) {
    let mx = 0, my = 0, raf;
    addEventListener('mousemove', e => {
      mx = e.clientX / innerWidth - .5; my = e.clientY / innerHeight - .5;
      cancelAnimationFrame(raf);
      raf = requestAnimationFrame(() => gls.forEach(g => {
        const d = +g.dataset.prof || .3;
        g.firstElementChild.style.transform = `translate(${mx * -90 * d}px, ${my * -70 * d}px)`;
      }));
    }, { passive: true });
  }

  /* ---- Año ---- */
  /* Gentle 3D tilt for service and detail cards */
  if (fino && !reduce) {
    $$('.b-card, .detalle').forEach(card => {
      card.addEventListener('pointermove', e => {
        const r = card.getBoundingClientRect();
        const x = (e.clientX - r.left) / r.width - .5;
        const y = (e.clientY - r.top) / r.height - .5;
        card.style.setProperty('--tilt-x', `${-y * 5}deg`);
        card.style.setProperty('--tilt-y', `${x * 6}deg`);
      }, { passive: true });
      card.addEventListener('pointerleave', () => {
        card.style.setProperty('--tilt-x', '0deg');
        card.style.setProperty('--tilt-y', '0deg');
      }, { passive: true });
    });
  }


  /* ---- Tarjetas de detalle: foco de luz con el ratón y, en móvil, la tarjeta centrada se enciende ---- */
  $$('.detalle').forEach(card => {
    if (!card.querySelector('.det-barra')) card.insertAdjacentHTML('beforeend', '<span class="det-barra" aria-hidden="true"></span>');
    if (!card.querySelector('.det-marca')) {
      const ic = card.querySelector('.ico-d svg');
      const m = document.createElement('span'); m.className = 'det-marca'; m.setAttribute('aria-hidden', 'true');
      if (ic) m.append(ic.cloneNode(true));
      card.append(m);
      card.insertAdjacentHTML('beforeend', '<span class="det-brillo" aria-hidden="true"></span>');
    }
    card.addEventListener('pointermove', e => {
      const r = card.getBoundingClientRect();
      card.style.setProperty('--mx', `${e.clientX - r.left}px`);
      card.style.setProperty('--my', `${e.clientY - r.top}px`);
    }, { passive: true });
  });
  if (!fino) {
    const ioF = new IntersectionObserver(es => es.forEach(e => e.target.classList.toggle('en-foco', e.isIntersecting)), { rootMargin: '-42% 0px -42% 0px' });
    $$('.detalle').forEach(c => ioF.observe(c));
  }

  $$('.anio').forEach(el => el.textContent = new Date().getFullYear());
})();
