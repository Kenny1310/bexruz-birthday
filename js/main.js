/**
 * BEXRUZBEK 12 YOSHDA! - 3D GRAND ODYSSEY JAVASCRIPT
 * Real Studio-Grade Audio Samples & Hybrid ASMR Synthesizer
 * Pure CSS 3D Glossy Spherical Balloons (Zero Box Clipping)
 */

document.addEventListener('DOMContentLoaded', () => {
  initGiftUnboxing();
  initStarfield();
  initFireworks();
  initConfetti();
  initAudioPlayer();
  init3DParallax();
  initAgeCounter();
  initBirthdayCake();
  initScratchCard();
  initPolaroidGallery();
  initWishesBoard();
  initBalloonGame();
  initInteractiveSounds();
  initSocialShare();
});

/* ==========================================================================
   1. STUDIO-GRADE AUDIO SAMPLES & ASMR ENGINE
   ========================================================================== */
const ASMRSound = {
  audioPops: [
    new Audio('audio/effects/pop_1.wav'),
    new Audio('audio/effects/pop_2.wav'),
    new Audio('audio/effects/pop_3.wav'),
    new Audio('audio/effects/pop_4.wav'),
    new Audio('audio/effects/pop_5.wav'),
    new Audio('audio/effects/pop_6.wav')
  ],
  audioMagic: new Audio('audio/effects/magic_chime.wav'),
  audioBlow: new Audio('audio/effects/candle_blow.wav'),
  audioApplause: new Audio('audio/effects/applause.wav'),
  audioScratch: new Audio('audio/effects/scratch.wav'),
  audioClick: new Audio('audio/effects/click.wav'),
  popIdx: 0,
  ctx: null,

  init() {
    if (!this.ctx) {
      const AudioCtx = window.AudioContext || window.webkitAudioContext;
      if (AudioCtx) this.ctx = new AudioCtx();
    }
    if (this.ctx && this.ctx.state === 'suspended') {
      this.ctx.resume();
    }
  },

  // 1. Juicy ASMR Balloon Pop (Real WAV sample with pitch cycle)
  playKalimbaPop() {
    try {
      const sound = this.audioPops[this.popIdx % this.audioPops.length].cloneNode();
      this.popIdx++;
      sound.volume = 0.85;
      sound.play().catch(e => this.fallbackPop());
    } catch(e) {
      this.fallbackPop();
    }
  },

  // 2. Magic Celestial Fairy Chimes (Unbox & Fireworks)
  playCelestialHarp() {
    try {
      this.audioMagic.currentTime = 0;
      this.audioMagic.volume = 0.75;
      this.audioMagic.play().catch(e => this.fallbackHarp());
    } catch(e) {
      this.fallbackHarp();
    }
  },

  // 3. Candle Blow Whisper & Singing Bowl
  playCandleBlow() {
    try {
      this.audioBlow.currentTime = 0;
      this.audioBlow.volume = 0.85;
      this.audioBlow.play().catch(e => {});
    } catch(e){}
  },

  // 4. Applause and Cheering for Birthday Wish
  playApplause() {
    try {
      this.audioApplause.currentTime = 0;
      this.audioApplause.volume = 0.7;
      this.audioApplause.play().catch(e => {});
    } catch(e){}
  },

  // 5. Scratch Ticket Texture
  playScratchTexture() {
    try {
      const s = this.audioScratch.cloneNode();
      s.volume = 0.45;
      s.play().catch(e => {});
    } catch(e){}
  },

  // 6. Tactile Zen Click
  playZenClick() {
    try {
      const c = this.audioClick.cloneNode();
      c.volume = 0.5;
      c.play().catch(e => {});
    } catch(e){}
  },

  // 7. Sparkle Rain
  playSparkleRain() {
    this.playCelestialHarp();
  },

  // 8. Wish Chime
  playWishChime() {
    this.playCelestialHarp();
    setTimeout(() => this.playApplause(), 300);
  },

  /* Web Audio Fallbacks */
  fallbackPop() {
    try {
      this.init();
      if (!this.ctx) return;
      const osc = this.ctx.createOscillator();
      const gain = this.ctx.createGain();
      osc.type = 'sine';
      osc.frequency.setValueAtTime(600, this.ctx.currentTime);
      osc.frequency.exponentialRampToValueAtTime(100, this.ctx.currentTime + 0.12);
      gain.gain.setValueAtTime(0.3, this.ctx.currentTime);
      gain.gain.exponentialRampToValueAtTime(0.01, this.ctx.currentTime + 0.12);
      osc.connect(gain);
      gain.connect(this.ctx.destination);
      osc.start();
      osc.stop(this.ctx.currentTime + 0.13);
    } catch(e){}
  },

  fallbackHarp() {
    try {
      this.init();
      if (!this.ctx) return;
      [523.25, 659.25, 783.99, 1046.50, 1318.51].forEach((freq, idx) => {
        const time = this.ctx.currentTime + idx * 0.08;
        const osc = this.ctx.createOscillator();
        const gain = this.ctx.createGain();
        osc.type = 'sine';
        osc.frequency.setValueAtTime(freq, time);
        gain.gain.setValueAtTime(0.15, time);
        gain.gain.exponentialRampToValueAtTime(0.001, time + 0.6);
        osc.connect(gain);
        gain.connect(this.ctx.destination);
        osc.start(time);
        osc.stop(time + 0.65);
      });
    } catch(e){}
  }
};

/* ==========================================================================
   2. GIFT UNBOXING SURPRISE INTRO
   ========================================================================== */
function initGiftUnboxing() {
  const overlay = document.getElementById('giftIntroOverlay');
  const giftBox = document.getElementById('giftBox3D');
  const openBtn = document.getElementById('openGiftBtn');
  const audio = document.getElementById('bdayAudio');

  function openGift() {
    ASMRSound.init();
    ASMRSound.playCelestialHarp();

    triggerFireworksBurst(window.innerWidth / 2, window.innerHeight / 2, 80);
    triggerConfetti(window.innerWidth / 2, window.innerHeight / 2, 120);

    if (giftBox) {
      giftBox.style.transform = 'scale(1.4) rotate(20deg)';
      giftBox.style.opacity = '0';
    }

    if (audio) {
      audio.play().then(() => {
        const navBtn = document.getElementById('navMusicBtn');
        if (navBtn) navBtn.classList.add('playing');
        const vinyl = document.getElementById('floatingVinyl');
        if (vinyl) vinyl.classList.add('spinning');
      }).catch(e => console.log('Audio autoplay prevented'));
    }

    setTimeout(() => {
      if (overlay) overlay.classList.add('hidden');
    }, 450);
  }

  if (giftBox) giftBox.addEventListener('click', openGift);
  if (openBtn) openBtn.addEventListener('click', openGift);
}

/* ==========================================================================
   3. STARFIELD CANVAS ENGINE
   ========================================================================== */
function initStarfield() {
  const canvas = document.getElementById('starsCanvas');
  if (!canvas) return;
  const ctx = canvas.getContext('2d');

  let stars = [];
  const count = 120;

  function resize() {
    canvas.width = window.innerWidth;
    canvas.height = window.innerHeight;
  }
  window.addEventListener('resize', resize);
  resize();

  for (let i = 0; i < count; i++) {
    stars.push({
      x: Math.random() * canvas.width,
      y: Math.random() * canvas.height,
      size: Math.random() * 2 + 0.8,
      speed: Math.random() * 0.3 + 0.1,
      alpha: Math.random(),
      alphaChange: (Math.random() - 0.5) * 0.02
    });
  }

  function render() {
    ctx.clearRect(0, 0, canvas.width, canvas.height);
    for (let s of stars) {
      s.y -= s.speed;
      if (s.y < 0) s.y = canvas.height;
      s.alpha += s.alphaChange;
      if (s.alpha <= 0.2 || s.alpha >= 1) s.alphaChange = -s.alphaChange;

      ctx.beginPath();
      ctx.arc(s.x, s.y, s.size, 0, Math.PI * 2);
      ctx.fillStyle = `rgba(255, 255, 255, ${Math.max(0.1, s.alpha)})`;
      ctx.fill();
    }
    requestAnimationFrame(render);
  }
  render();
}

/* ==========================================================================
   4. FIREWORKS CANVAS ENGINE
   ========================================================================== */
let fwParticles = [];
let fwCtx = null;
let fwAnimId = null;

function initFireworks() {
  const canvas = document.getElementById('fireworksCanvas');
  if (!canvas) return;
  fwCtx = canvas.getContext('2d');

  function resize() {
    canvas.width = window.innerWidth;
    canvas.height = window.innerHeight;
  }
  window.addEventListener('resize', resize);
  resize();

  document.querySelectorAll('.trigger-fireworks-btn').forEach(btn => {
    btn.addEventListener('click', (e) => {
      const rect = btn.getBoundingClientRect();
      const x = rect.left + rect.width / 2;
      const y = rect.top + rect.height / 2;
      triggerFireworksBurst(x, y, 90);
      ASMRSound.playSparkleRain();
    });
  });
}

function triggerFireworksBurst(x, y, count = 70) {
  const colors = ['#FFD700', '#FF4D6D', '#00F0FF', '#06D6A0', '#9D4EDD', '#FF9E00', '#FFFFFF'];
  for (let i = 0; i < count; i++) {
    const angle = Math.random() * Math.PI * 2;
    const speed = Math.random() * 10 + 3;
    fwParticles.push({
      x: x,
      y: y,
      vx: Math.cos(angle) * speed,
      vy: Math.sin(angle) * speed,
      size: Math.random() * 4 + 2,
      color: colors[Math.floor(Math.random() * colors.length)],
      alpha: 1,
      decay: Math.random() * 0.02 + 0.015,
      gravity: 0.15
    });
  }

  if (!fwAnimId) {
    animateFireworks();
  }
}

function animateFireworks() {
  if (!fwCtx) return;
  fwCtx.clearRect(0, 0, fwCtx.canvas.width, fwCtx.canvas.height);

  for (let i = fwParticles.length - 1; i >= 0; i--) {
    const p = fwParticles[i];
    p.vy += p.gravity;
    p.x += p.vx;
    p.y += p.vy;
    p.alpha -= p.decay;

    fwCtx.save();
    fwCtx.globalAlpha = Math.max(0, p.alpha);
    fwCtx.fillStyle = p.color;
    fwCtx.shadowBlur = 10;
    fwCtx.shadowColor = p.color;
    fwCtx.beginPath();
    fwCtx.arc(p.x, p.y, p.size, 0, Math.PI * 2);
    fwCtx.fill();
    fwCtx.restore();

    if (p.alpha <= 0) {
      fwParticles.splice(i, 1);
    }
  }

  if (fwParticles.length > 0) {
    fwAnimId = requestAnimationFrame(animateFireworks);
  } else {
    fwAnimId = null;
  }
}

/* ==========================================================================
   5. CONFETTI ENGINE
   ========================================================================== */
let confettiParticles = [];
let confettiCtx = null;
let confettiAnimId = null;

function initConfetti() {
  const canvas = document.getElementById('confettiCanvas');
  if (!canvas) return;
  confettiCtx = canvas.getContext('2d');

  function resize() {
    canvas.width = window.innerWidth;
    canvas.height = window.innerHeight;
  }
  window.addEventListener('resize', resize);
  resize();
}

function triggerConfetti(startX, startY, count = 60) {
  const colors = ['#FFD700', '#FF4D6D', '#00F0FF', '#06D6A0', '#FF758F', '#FFFFFF'];
  const shapes = ['rect', 'circle', 'ribbon'];

  for (let i = 0; i < count; i++) {
    const angle = Math.random() * Math.PI * 2;
    const speed = Math.random() * 12 + 4;
    confettiParticles.push({
      x: startX || window.innerWidth / 2,
      y: startY || window.innerHeight / 2,
      vx: Math.cos(angle) * speed,
      vy: Math.sin(angle) * speed - 6,
      size: Math.random() * 8 + 6,
      color: colors[Math.floor(Math.random() * colors.length)],
      shape: shapes[Math.floor(Math.random() * shapes.length)],
      rotation: Math.random() * 360,
      rotSpeed: (Math.random() - 0.5) * 12,
      gravity: 0.28,
      drag: 0.96,
      opacity: 1,
      life: Math.random() * 100 + 80
    });
  }

  if (!confettiAnimId) {
    animateConfetti();
  }
}

function animateConfetti() {
  if (!confettiCtx) return;
  confettiCtx.clearRect(0, 0, confettiCtx.canvas.width, confettiCtx.canvas.height);

  for (let i = confettiParticles.length - 1; i >= 0; i--) {
    const p = confettiParticles[i];
    p.vx *= p.drag;
    p.vy *= p.drag;
    p.vy += p.gravity;
    p.x += p.vx;
    p.y += p.vy;
    p.rotation += p.rotSpeed;
    p.life--;
    if (p.life < 30) p.opacity = p.life / 30;

    confettiCtx.save();
    confettiCtx.translate(p.x, p.y);
    confettiCtx.rotate((p.rotation * Math.PI) / 180);
    confettiCtx.globalAlpha = Math.max(0, p.opacity);
    confettiCtx.fillStyle = p.color;

    if (p.shape === 'rect') {
      confettiCtx.fillRect(-p.size / 2, -p.size / 4, p.size, p.size / 2);
    } else if (p.shape === 'circle') {
      confettiCtx.beginPath();
      confettiCtx.arc(0, 0, p.size / 2, 0, Math.PI * 2);
      confettiCtx.fill();
    } else {
      confettiCtx.fillRect(-p.size / 2, -p.size / 6, p.size * 1.5, p.size / 3);
    }
    confettiCtx.restore();

    if (p.life <= 0 || p.y > window.innerHeight + 50) {
      confettiParticles.splice(i, 1);
    }
  }

  if (confettiParticles.length > 0) {
    confettiAnimId = requestAnimationFrame(animateConfetti);
  } else {
    confettiAnimId = null;
  }
}

/* ==========================================================================
   6. 3D TILT EFFECT ON HERO CARD
   ========================================================================== */
function init3DParallax() {
  const card = document.getElementById('hero3DCard');
  if (!card) return;

  const wrapper = card.parentElement;
  if (!wrapper) return;

  wrapper.addEventListener('mousemove', (e) => {
    const rect = wrapper.getBoundingClientRect();
    const x = e.clientX - rect.left - rect.width / 2;
    const y = e.clientY - rect.top - rect.height / 2;

    const rotY = (x / (rect.width / 2)) * 14;
    const rotX = -(y / (rect.height / 2)) * 14;

    card.style.transform = `rotateX(${rotX}deg) rotateY(${rotY}deg) scale(1.03)`;
  });

  wrapper.addEventListener('mouseleave', () => {
    card.style.transform = 'rotateX(0deg) rotateY(0deg) scale(1)';
  });
}

/* ==========================================================================
   7. AUDIO PLAYER (JAHONGIR OTAJONOV - HAPPY BIRTHDAY)
   ========================================================================== */
function initAudioPlayer() {
  const audio = document.getElementById('bdayAudio');
  const navBtn = document.getElementById('navMusicBtn');
  const floatingPlayer = document.getElementById('floatingCyberPlayer');
  const floatingBtn = document.getElementById('floatingPlayBtn');
  const vinyl = document.getElementById('floatingVinyl');
  const progressBar = document.getElementById('playerProgress');
  const timeDisplay = document.getElementById('playerTime');
  const statusBadge = document.getElementById('playerStatusBadge');

  if (!audio) return;

  let isPlaying = false;

  function updatePlayState(playing) {
    isPlaying = playing;
    if (navBtn) {
      navBtn.classList.toggle('playing', playing);
      const textSpan = navBtn.querySelector('.btn-text');
      if (textSpan) textSpan.textContent = playing ? "Musiqa to'xtatish ⏸️" : "Musiqani yoqish 🎵";
    }
    if (floatingPlayer) {
      floatingPlayer.classList.toggle('is-playing', playing);
    }
    if (floatingBtn) {
      const playIcon = floatingBtn.querySelector('.play-icon');
      const pauseIcon = floatingBtn.querySelector('.pause-icon');
      if (playIcon && pauseIcon) {
        playIcon.style.display = playing ? 'none' : 'inline-flex';
        pauseIcon.style.display = playing ? 'inline-flex' : 'none';
      }
    }
    if (statusBadge) {
      statusBadge.textContent = playing ? "Yangramoqda 🎵" : "To'xtatilgan ⏸️";
    }
    if (vinyl) {
      vinyl.classList.toggle('spinning', playing);
    }
  }

  function togglePlay() {
    ASMRSound.init();
    if (audio.paused) {
      audio.play().then(() => {
        updatePlayState(true);
        ASMRSound.playCelestialHarp();
        triggerFireworksBurst(window.innerWidth / 2, window.innerHeight * 0.4, 50);
      }).catch(err => console.log(err));
    } else {
      audio.pause();
      updatePlayState(false);
      ASMRSound.playZenClick();
    }
  }

  if (navBtn) navBtn.addEventListener('click', togglePlay);
  if (floatingBtn) floatingBtn.addEventListener('click', togglePlay);

  audio.addEventListener('timeupdate', () => {
    if (progressBar && audio.duration) {
      const percent = (audio.currentTime / audio.duration) * 100;
      progressBar.style.width = percent + '%';
    }
    if (timeDisplay) {
      const curM = Math.floor(audio.currentTime / 60);
      const curS = Math.floor(audio.currentTime % 60).toString().padStart(2, '0');
      const durM = Math.floor((audio.duration || 0) / 60);
      const durS = Math.floor((audio.duration || 0) % 60).toString().padStart(2, '0');
      timeDisplay.textContent = `${curM}:${curS} / ${durM}:${durS}`;
    }
  });

  audio.addEventListener('play', () => updatePlayState(true));
  audio.addEventListener('pause', () => updatePlayState(false));
}

/* ==========================================================================
   8. LIVE AGE ODYSSEY CALCULATOR
   ========================================================================== */
function initAgeCounter() {
  const birthDate = new Date('2014-09-07T00:00:00');

  const yrsEl = document.getElementById('liveYears');
  const mosEl = document.getElementById('liveMonths');
  const dysEl = document.getElementById('liveDays');
  const hrsEl = document.getElementById('liveHours');
  const minEl = document.getElementById('liveMinutes');
  const secEl = document.getElementById('liveSeconds');

  const nextDaysEl = document.getElementById('nextDays');
  const nextHoursEl = document.getElementById('nextHours');
  const nextMinutesEl = document.getElementById('nextMinutes');
  const nextSecondsEl = document.getElementById('nextSeconds');

  function update() {
    const now = new Date();

    let years = now.getFullYear() - birthDate.getFullYear();
    let months = now.getMonth() - birthDate.getMonth();
    let days = now.getDate() - birthDate.getDate();

    if (days < 0) {
      months--;
      const prevMonth = new Date(now.getFullYear(), now.getMonth(), 0);
      days += prevMonth.getDate();
    }
    if (months < 0) {
      years--;
      months += 12;
    }

    const hours = now.getHours();
    const minutes = now.getMinutes();
    const seconds = now.getSeconds();

    if (yrsEl) yrsEl.textContent = years;
    if (mosEl) mosEl.textContent = months;
    if (dysEl) dysEl.textContent = days;
    if (hrsEl) hrsEl.textContent = hours.toString().padStart(2, '0');
    if (minEl) minEl.textContent = minutes.toString().padStart(2, '0');
    if (secEl) secEl.textContent = seconds.toString().padStart(2, '0');

    let nextBday = new Date(now.getFullYear(), 8, 7, 0, 0, 0);
    if (now > nextBday) {
      nextBday = new Date(now.getFullYear() + 1, 8, 7, 0, 0, 0);
    }

    const diff = nextBday - now;
    if (diff > 0) {
      const dDays = Math.floor(diff / (1000 * 60 * 60 * 24));
      const dHours = Math.floor((diff / (1000 * 60 * 60)) % 24);
      const dMinutes = Math.floor((diff / (1000 * 60)) % 60);
      const dSeconds = Math.floor((diff / 1000) % 60);

      if (nextDaysEl) nextDaysEl.textContent = dDays;
      if (nextHoursEl) nextHoursEl.textContent = dHours.toString().padStart(2, '0');
      if (nextMinutesEl) nextMinutesEl.textContent = dMinutes.toString().padStart(2, '0');
      if (nextSecondsEl) nextSecondsEl.textContent = dSeconds.toString().padStart(2, '0');
    }
  }

  update();
  setInterval(update, 1000);
}

/* ==========================================================================
   9. 3D REALISTIC CAKE & CANDLES
   ========================================================================== */
function initBirthdayCake() {
  const blowBtn = document.getElementById('blowCandlesBtn');
  const relightBtn = document.getElementById('relightCandlesBtn');
  const candleItems = document.querySelectorAll('.candle-unit, .candle-item');
  const flames = document.querySelectorAll('.c-flame');
  const banner = document.getElementById('cakeWishBanner');

  let areLit = true;

  function blowAll() {
    if (!areLit) return;
    areLit = false;
    ASMRSound.playCandleBlow();

    flames.forEach(f => f.classList.add('extinguished'));
    document.querySelectorAll('.c-smoke').forEach(s => {
      s.classList.add('active');
      setTimeout(() => s.classList.remove('active'), 1300);
    });

    if (banner) banner.classList.add('visible');

    setTimeout(() => {
      ASMRSound.playCelestialHarp();
      ASMRSound.playApplause();
      triggerFireworksBurst(window.innerWidth / 2, window.innerHeight * 0.45, 120);
      triggerConfetti(window.innerWidth / 2, window.innerHeight * 0.45, 80);
    }, 450);
  }

  function relightAll() {
    areLit = true;
    flames.forEach(f => f.classList.remove('extinguished'));
    if (banner) banner.classList.remove('visible');
    ASMRSound.playZenClick();
  }

  if (blowBtn) blowBtn.addEventListener('click', blowAll);
  if (relightBtn) relightBtn.addEventListener('click', relightAll);

  candleItems.forEach(item => {
    item.addEventListener('click', () => {
      const f = item.querySelector('.c-flame');
      const s = item.querySelector('.c-smoke');
      if (f && !f.classList.contains('extinguished')) {
        ASMRSound.playCandleBlow();
        f.classList.add('extinguished');
        if (s) {
          s.classList.add('active');
          setTimeout(() => s.classList.remove('active'), 1300);
        }

        const allDone = Array.from(flames).every(fl => fl.classList.contains('extinguished'));
        if (allDone) {
          areLit = false;
          if (banner) banner.classList.add('visible');
          setTimeout(() => {
            ASMRSound.playCelestialHarp();
            ASMRSound.playApplause();
            triggerFireworksBurst(window.innerWidth / 2, window.innerHeight * 0.4, 100);
          }, 450);
        }
      }
    });
  });
}

/* ==========================================================================
   10. INTERACTIVE SCRATCH CARD
   ========================================================================== */
function initScratchCard() {
  const canvas = document.getElementById('scratchCanvas');
  if (!canvas) return;
  const ctx = canvas.getContext('2d');

  canvas.width = 320;
  canvas.height = 200;

  const grad = ctx.createLinearGradient(0, 0, 320, 200);
  grad.addColorStop(0, '#FFD700');
  grad.addColorStop(0.5, '#FFF275');
  grad.addColorStop(1, '#B8860B');
  ctx.fillStyle = grad;
  ctx.fillRect(0, 0, 320, 200);

  ctx.fillStyle = '#1A0B2E';
  ctx.font = 'bold 18px "Plus Jakarta Sans", sans-serif';
  ctx.textAlign = 'center';
  ctx.fillText('✨ QIRING VA KO\'RING! ✨', 160, 105);

  let isDrawing = false;
  let scratched = false;
  let lastSoundTime = 0;

  function getPos(e) {
    const rect = canvas.getBoundingClientRect();
    const clientX = e.touches ? e.touches[0].clientX : e.clientX;
    const clientY = e.touches ? e.touches[0].clientY : e.clientY;
    return {
      x: clientX - rect.left,
      y: clientY - rect.top
    };
  }

  function scratch(e) {
    if (!isDrawing) return;
    const pos = getPos(e);
    ctx.globalCompositeOperation = 'destination-out';
    ctx.beginPath();
    ctx.arc(pos.x, pos.y, 22, 0, Math.PI * 2);
    ctx.fill();

    const now = Date.now();
    if (now - lastSoundTime > 90) {
      ASMRSound.playScratchTexture();
      lastSoundTime = now;
    }

    if (!scratched) {
      scratched = true;
      setTimeout(() => {
        ASMRSound.playCelestialHarp();
        triggerFireworksBurst(window.innerWidth / 2, window.innerHeight * 0.6, 70);
      }, 500);
    }
  }

  canvas.addEventListener('mousedown', (e) => { isDrawing = true; scratch(e); });
  window.addEventListener('mouseup', () => { isDrawing = false; });
  canvas.addEventListener('mousemove', scratch);

  canvas.addEventListener('touchstart', (e) => { isDrawing = true; scratch(e); });
  window.addEventListener('touchend', () => { isDrawing = false; });
  canvas.addEventListener('touchmove', scratch);
}

/* ==========================================================================
   11. MEMORIES GALLERY & LUXURY FULLSCREEN LIGHTBOX
   ========================================================================== */
function initPolaroidGallery() {
  const cards = document.querySelectorAll('.epic-photo-card');
  const modal = document.getElementById('lightboxModal');
  const modalImg = document.getElementById('lightboxImg');
  const modalCap = document.getElementById('lightboxCap');
  const counterBadge = document.getElementById('lightboxCounter');
  const closeBtn = document.getElementById('lightboxClose');
  const prevBtn = document.getElementById('lightboxPrev');
  const nextBtn = document.getElementById('lightboxNext');
  const filterBtns = document.querySelectorAll('.g-filter-btn');

  let currentIndex = 0;
  const cardList = Array.from(cards);

  function openLightbox(index) {
    if (index < 0) index = cardList.length - 1;
    if (index >= cardList.length) index = 0;
    currentIndex = index;

    const card = cardList[currentIndex];
    const img = card.querySelector('img');
    const cap = card.querySelector('.epic-card-title');

    if (modalImg && img) modalImg.src = img.src;
    if (modalCap && cap) modalCap.textContent = cap.textContent;
    if (counterBadge) counterBadge.textContent = `${currentIndex + 1} / ${cardList.length}`;

    if (modal) {
      modal.classList.add('active');
      document.body.classList.add('lightbox-open');
    }
    ASMRSound.playZenClick();
  }

  function closeLightbox() {
    if (modal) {
      modal.classList.remove('active');
      document.body.classList.remove('lightbox-open');
    }
    ASMRSound.playZenClick();
  }

  cardList.forEach((card, idx) => {
    card.addEventListener('click', () => openLightbox(idx));
  });

  if (closeBtn) closeBtn.addEventListener('click', (e) => { e.stopPropagation(); closeLightbox(); });
  if (prevBtn) prevBtn.addEventListener('click', (e) => { e.stopPropagation(); openLightbox(currentIndex - 1); });
  if (nextBtn) nextBtn.addEventListener('click', (e) => { e.stopPropagation(); openLightbox(currentIndex + 1); });

  if (modal) {
    modal.addEventListener('click', (e) => {
      if (e.target === modal || e.target.classList.contains('lightbox-stage')) {
        closeLightbox();
      }
    });
  }

  // Touch Swipe gestures on Mobile
  let touchStartX = 0;
  let touchStartY = 0;
  let touchEndX = 0;
  let touchEndY = 0;

  if (modal) {
    modal.addEventListener('touchstart', (e) => {
      touchStartX = e.changedTouches[0].screenX;
      touchStartY = e.changedTouches[0].screenY;
    }, { passive: true });

    modal.addEventListener('touchend', (e) => {
      touchEndX = e.changedTouches[0].screenX;
      touchEndY = e.changedTouches[0].screenY;
      handleSwipe();
    }, { passive: true });
  }

  function handleSwipe() {
    const diffX = touchEndX - touchStartX;
    const diffY = touchEndY - touchStartY;

    if (Math.abs(diffX) > Math.abs(diffY)) {
      if (diffX > 40) {
        openLightbox(currentIndex - 1); // Swipe Right -> Prev
      } else if (diffX < -40) {
        openLightbox(currentIndex + 1); // Swipe Left -> Next
      }
    } else {
      if (diffY > 80) {
        closeLightbox(); // Swipe Down -> Close
      }
    }
  }

  document.addEventListener('keydown', (e) => {
    if (!modal || !modal.classList.contains('active')) return;
    if (e.key === 'Escape') closeLightbox();
    if (e.key === 'ArrowLeft') openLightbox(currentIndex - 1);
    if (e.key === 'ArrowRight') openLightbox(currentIndex + 1);
  });

  filterBtns.forEach(btn => {
    btn.addEventListener('click', () => {
      filterBtns.forEach(b => b.classList.remove('active'));
      btn.classList.add('active');
      const filter = btn.dataset.filter;
      ASMRSound.playZenClick();

      cardList.forEach(card => {
        const category = card.dataset.category || 'all';
        if (filter === 'all' || category.includes(filter)) {
          card.style.display = 'block';
        } else {
          card.style.display = 'none';
        }
      });
    });
  });
}

/* ==========================================================================
   12. COSMIC WISHES BOARD
   ========================================================================== */
function initWishesBoard() {
  const form = document.getElementById('wishForm');
  const wishesGrid = document.getElementById('wishesGrid');
  const colorBtns = document.querySelectorAll('.c-color-btn');

  let selectedBorder = 'gold-border';

  colorBtns.forEach(btn => {
    btn.addEventListener('click', () => {
      colorBtns.forEach(b => b.classList.remove('active'));
      btn.classList.add('active');
      selectedBorder = btn.dataset.color + '-border';
      ASMRSound.playZenClick();
    });
  });

  const defaultWishes = [
    {
      name: "Ota-onangiz",
      text: "Azizimiz Bexruzbek! 12 yoshing muborak bo'lsin! Doimo sog'-salomat, baxtli va xalqimiz faxrlanadigan mard yigit bo'lgin! ❤️🎂",
      border: "gold-border",
      date: "07.09.2026"
    },
    {
      name: "Aka-ukalar & Oila",
      text: "Tug'ilgan kuning qutlug' bo'lsin, chempion! Har bir kuning bayramona va yangi marralarga to'la bo'lsin! 🚀🎉",
      border: "pink-border",
      date: "07.09.2026"
    },
    {
      name: "Eng yaqin do'stlaring",
      text: "Bexruz, 12 yosh muborak! Maktabda a'lo baholar, sportda yorqin g'alabalar tilaymiz! 🎮⚽",
      border: "cyan-border",
      date: "07.09.2026"
    },
    {
      name: "Ustozlar va Yaqinlar",
      text: "Bexruzbek! Ilm yo'lida peshqadam bo'l, orzularing barchasi amalga oshsin! Katta bayraming bilan! 🌟📚",
      border: "green-border",
      date: "07.09.2026"
    }
  ];

  function getSavedWishes() {
    try {
      const saved = localStorage.getItem('bexruz_epic_wishes');
      return saved ? JSON.parse(saved) : defaultWishes;
    } catch(e) {
      return defaultWishes;
    }
  }

  function saveWishes(wishes) {
    try {
      localStorage.setItem('bexruz_epic_wishes', JSON.stringify(wishes));
    } catch(e){}
  }

  function renderWishes() {
    if (!wishesGrid) return;
    const list = getSavedWishes();
    wishesGrid.innerHTML = '';

    list.forEach(w => {
      const card = document.createElement('div');
      card.className = `cosmic-wish-card ${w.border || 'gold-border'}`;
      card.innerHTML = `
        <div class="wish-card-text">«${w.text}»</div>
        <div class="wish-card-footer">
          <span>👑 ${w.name}</span>
          <span style="opacity:0.6">${w.date || ''}</span>
        </div>
      `;
      wishesGrid.appendChild(card);
    });
  }

  if (form) {
    form.addEventListener('submit', (e) => {
      e.preventDefault();
      const nameInput = document.getElementById('wishName');
      const textInput = document.getElementById('wishText');

      if (!nameInput.value.trim() || !textInput.value.trim()) return;

      const newWish = {
        name: nameInput.value.trim(),
        text: textInput.value.trim(),
        border: selectedBorder,
        date: new Date().toLocaleDateString('uz-UZ')
      };

      const wishes = getSavedWishes();
      wishes.unshift(newWish);
      saveWishes(wishes);
      renderWishes();

      nameInput.value = '';
      textInput.value = '';

      ASMRSound.playWishChime();
      triggerFireworksBurst(window.innerWidth / 2, window.innerHeight * 0.7, 70);
    });
  }

  renderWishes();
}

/* ==========================================================================
   13. BALLOON POPPING GAME (PURE 3D CSS BALLOONS - ZERO BOX CLIPPING)
   ========================================================================== */
function initBalloonGame() {
  const arena = document.getElementById('gameArena');
  const scoreDisplay = document.getElementById('gameScore');
  const startOverlay = document.getElementById('gameStartOverlay');
  const startBtn = document.getElementById('startGameBtn');

  if (!arena || !startBtn) return;

  let score = 0;
  let gameInterval = null;
  let isGameRunning = false;

  const balloonColors = [
    { main: '#FF4D6D', dark: '#A30026' },
    { main: '#FFD700', dark: '#B8860B' },
    { main: '#00F0FF', dark: '#007A87' },
    { main: '#06D6A0', dark: '#047857' },
    { main: '#9D4EDD', dark: '#5A189A' },
    { main: '#FF758F', dark: '#C9184A' }
  ];

  function spawnBalloon() {
    if (!isGameRunning) return;
    const b = document.createElement('div');
    b.className = 'floating-game-balloon';
    const c = balloonColors[Math.floor(Math.random() * balloonColors.length)];

    const scale = (Math.random() * 0.35 + 0.85).toFixed(2);
    const left = Math.random() * (arena.clientWidth - 90) + 15;
    const duration = (Math.random() * 2.2 + 3.0).toFixed(1);

    b.style.left = left + 'px';
    b.style.transform = `scale(${scale})`;
    b.style.animationDuration = duration + 's';

    // Pure 3D Glossy HTML/CSS Balloon Structure
    b.innerHTML = `
      <div class="balloon-body-3d" style="background: radial-gradient(circle at 35% 28%, #FFFFFF 0%, ${c.main} 55%, ${c.dark} 100%);">
        <div class="balloon-shine"></div>
      </div>
      <div class="balloon-knot-3d" style="background: ${c.dark};"></div>
      <div class="balloon-string-3d"></div>
    `;

    b.addEventListener('click', (e) => {
      e.stopPropagation();
      // Plays rich studio-quality ASMR pop
      ASMRSound.playKalimbaPop();
      score += 10;
      if (scoreDisplay) scoreDisplay.textContent = score;

      const rect = b.getBoundingClientRect();
      triggerFireworksBurst(rect.left + rect.width / 2, rect.top + rect.height / 2, 22);

      b.remove();
    });

    arena.appendChild(b);

    setTimeout(() => {
      if (b && b.parentElement) b.remove();
    }, duration * 1000);
  }

  function startGame() {
    isGameRunning = true;
    score = 0;
    if (scoreDisplay) scoreDisplay.textContent = '0';
    if (startOverlay) startOverlay.style.display = 'none';
    ASMRSound.playCelestialHarp();

    if (gameInterval) clearInterval(gameInterval);
    gameInterval = setInterval(spawnBalloon, 650);
  }

  startBtn.addEventListener('click', startGame);
}

/* ==========================================================================
   14. GLOBAL INTERACTIVE SOUND HOOKS
   ========================================================================== */
function initInteractiveSounds() {
  document.querySelectorAll('.nav-link').forEach(link => {
    link.addEventListener('click', () => ASMRSound.playZenClick());
  });

  const firstClickListener = () => {
    ASMRSound.init();
    document.removeEventListener('click', firstClickListener);
  };
  document.addEventListener('click', firstClickListener, { once: true });
}

/* ==========================================================================
   15. DYNAMIC SOCIAL SHARING LINKS (TELEGRAM & WHATSAPP)
   ========================================================================== */
function initSocialShare() {
  const currentUrl = window.location.href;
  const shareText = "🎉 Bugun Bexruzbek 12 yoshga to'ldi! Saytga kiring, 3D tort shamini o'chiring va unutilmas xotiralarni birga nishonlang! 🎂✨";
  
  const tgUrl = `https://t.me/share/url?url=${encodeURIComponent(currentUrl)}&text=${encodeURIComponent(shareText)}`;
  const waUrl = `https://api.whatsapp.com/send?text=${encodeURIComponent(shareText + "\n" + currentUrl)}`;

  const tgBtn = document.getElementById('shareTelegramBtn');
  const waBtn = document.getElementById('shareWhatsappBtn');
  const tgFoot = document.getElementById('shareTelegramFooterBtn');
  const waFoot = document.getElementById('shareWhatsappFooterBtn');

  if (tgBtn) tgBtn.href = tgUrl;
  if (waBtn) waBtn.href = waUrl;
  if (tgFoot) tgFoot.href = tgUrl;
  if (waFoot) waFoot.href = waUrl;
}
