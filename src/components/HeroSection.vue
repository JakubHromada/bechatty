<template>
  <section
    id="home"
    class="hero relative overflow-hidden bg-linen"
    :class="'hero--' + phase"
    @mousemove="onHeroMouseMove"
    @mouseleave="onHeroLeave"
  >
    <div class="section-wrap hero-grid">

      <div class="hero-copy bubble-safe">
        <h1 class="hero-title">{{ t(headline.en, headline.pl) }}</h1>
        <p class="hero-sub">{{ t(headline.subEn, headline.subPl) }}</p>

        <div class="hero-actions">
          <a href="#contact" class="btn-primary">{{ t('Book a trial lesson', 'Umów lekcję próbną') }}</a>
        </div>
        <ul class="hero-facts">
          <li v-for="s in stats" :key="s.en">
            <a v-if="s.href" :href="s.href" target="_blank" rel="noopener" class="hero-facts__link">
              <span class="hero-facts__num num">{{ s.value }}</span>{{ ' ' }}
              <span class="hero-facts__label">{{ t(s.en, s.pl) }}</span>
              <span class="sr-only"> {{ t('(opens in a new tab)', '(otwiera się w nowej karcie)') }}</span>
            </a>
            <template v-else>
              <span class="hero-facts__num num">{{ s.value }}</span>
              <span class="hero-facts__label">{{ t(s.en, s.pl) }}</span>
            </template>
          </li>
        </ul>
      </div>

      <!-- The logo at hero scale: the coral bubble behind, the blue bubble in
           front holding Ola's photo. Geometry is the logo's own (viewBox units). -->
      <div ref="mark" class="mark bubble-safe">
        <div ref="coralLayer" class="mark-layer mark-layer--coral">
          <svg class="mark-svg" viewBox="-20 -20 540 640" aria-hidden="true">
            <rect width="375" height="348" rx="75" fill="var(--terra)" />
            <polygon points="111,346 130,410 160,346" fill="var(--terra)" />
          </svg>
        </div>
        <div ref="blueLayer" class="mark-layer mark-layer--blue">
          <svg class="mark-svg" viewBox="-20 -20 540 640" aria-hidden="true">
            <!-- the photo sits 10 units inside, so a blue rim keeps the bubble (and its tail) whole -->
            <rect x="150" y="100" width="350" height="440" rx="72" fill="var(--sage)" />
            <polygon points="270,538 286,598 316,538" fill="var(--sage)" />
          </svg>
          <!-- sizes = the photo's real width: 61% of the mark, at most 440px wide on phones and about 545px on desktop -->
          <picture>
            <source type="image/avif"
              srcset="/ola_image-480.avif 480w, /ola_image-720.avif 720w, /ola_image-900.avif 900w, /ola_image-1400.avif 1400w"
              sizes="(max-width: 719.9px) min(55vw, 269px), min(30vw, 350px)" />
            <img
              ref="photo"
              src="/ola_image.jpg"
              srcset="/ola_image-480.webp 480w, /ola_image-720.webp 720w, /ola_image-900.webp 900w, /ola_image-1400.webp 1400w, /ola_image.jpg 2156w"
              sizes="(max-width: 719.9px) min(55vw, 269px), min(30vw, 350px)"
              decoding="async"
              :alt="t('Aleksandra Susek-Hromada, English teacher', 'Aleksandra Susek-Hromada, nauczycielka języka angielskiego')"
              class="mark-photo"
              width="2156" height="3840"
              fetchpriority="high"
            />
          </picture>
          <svg class="mark-svg mark-dots" viewBox="-20 -20 540 640" aria-hidden="true">
            <circle ref="dot0" cx="238" cy="290" r="31" />
            <circle ref="dot1" cx="325" cy="290" r="31" />
            <circle ref="dot2" cx="412" cy="290" r="31" />
          </svg>
        </div>
      </div>

    </div>

    <!-- A word floats up wherever the cursor lingers: the Polish word and its
         English twin, in the logo's speech bubble. It steps out of the way over
         anything with text of its own, so it never fights what it's near. -->
    <TransitionGroup name="bubble-pop" tag="div" class="word-bubbles" aria-hidden="true">
      <span v-for="b in bubbles" :key="b.id" class="word-bubble" :style="{ left: b.x + 'px', top: b.y + 'px' }">
        <span class="bubble-pl">{{ b.pl }}</span>
        <span class="bubble-en">{{ b.en }}</span>
      </span>
    </TransitionGroup>
  </section>
</template>

<script setup>
import { ref, nextTick, onMounted, onUnmounted } from 'vue'
import { useLanguage } from '../composables/useLanguage'

const { t } = useLanguage()

const headline = {
  en: 'Speak English with confidence, not hesitation',
  pl: 'Mów po angielsku pewnie i bez blokady',
  subEn: 'Practical and effective online English lessons for teenagers and adults.',
  subPl: 'Praktyczne i skuteczne lekcje języka angielskiego online dla młodzieży i dorosłych.',
}

const stats = [
  { value: '10+',  en: 'years of teaching', pl: 'lat doświadczenia' },
  { value: '250+', en: 'students taught',   pl: 'uczniów' },
  { value: '5.0',  en: 'rating on e\u2011korepetycje.net', pl: 'ocena na e\u2011korepetycje.net',   // non-breaking hyphen
    href: 'https://www.e-korepetycje.net/aleksandraaleksandra92' },
]

/* ── The arrival. Timeline, ms after the mark comes into view ──
 *    0  coral bubble grows out of its tail: squash, stretch, settle  (squash and stretch, follow-through)
 *  110  blue bubble does the same, overlapping                       (overlapping action)
 *  340  typing dots hop once, 77ms apart: she is typing              (anticipation)
 *  770  outer dots slide into the middle one                         (anticipation)
 *  950  the middle dot fades and Ola's photo opens out of it         (staging)
 * The photo is the page's largest paint on desktop, so the opening stays early.
 */
const AT = { coral: 0, blue: 110, dots: 340, gather: 770, open: 950 }
const BUBBLE = {
  dur: 530,
  easing: 'cubic-bezier(0.32, 0.72, 0, 1)',
  keys: [
    { transform: 'translateY(28px) scale(0.86, 0.86)', opacity: 0 },
    { opacity: 1, offset: 0.15 },          // solid early, so blue never mixes muddy over coral
    { transform: 'translateY(-4px) scale(1.05, 0.95)', offset: 0.55 },
    { transform: 'translateY(0) scale(0.985, 1.02)', offset: 0.78 },
    { transform: 'none', opacity: 1 },
  ],
}
const DOTS = { hop: 16, gap: 77, round: 320, rounds: 1, spacing: 87, gatherDur: 180 }
const OPEN = { dur: 700, easing: 'cubic-bezier(0.32, 0.72, 0, 1)', at: '50% 43%', from: '4%', to: '80%' }
const DEPTH = { coral: -12, blue: 16, k: 0.08, damping: 0.82 }

const mark = ref(null), coralLayer = ref(null), blueLayer = ref(null), photo = ref(null)
const dot0 = ref(null), dot1 = ref(null), dot2 = ref(null)
// 'wait' = before the arrival: bubbles not yet there, photo closed to the middle dot. The prerendered snapshot keeps this state, so the arrival
// plays in full for every visitor. 'play' = arriving. 'open' = settled.
const phase = ref('wait')
const reduceMotion = window.matchMedia('(prefers-reduced-motion: reduce)').matches
const snapshot = !!window.__BC_SNAPSHOT__          // the build's prerender is capturing the page
let observer = null

function playArrival() {
  const dots = [dot0.value, dot1.value, dot2.value]
  const T = AT
  phase.value = 'play'
  coralLayer.value.animate(BUBBLE.keys, { duration: BUBBLE.dur, delay: T.coral, easing: BUBBLE.easing, fill: 'backwards' })
  blueLayer.value.animate(BUBBLE.keys, { duration: BUBBLE.dur, delay: T.blue, easing: BUBBLE.easing, fill: 'backwards' })
  // One timeline per dot, so the hops and the gather never fight over transform.
  dots.forEach((d, i) => {
    const start = T.dots + i * DOTS.gap
    const len = T.gather + DOTS.gatherDur - start
    const at = ms => Math.min(1, Math.max(0, ms / len))
    const keys = [{ offset: 0, transform: 'translate(0px, 0px) scale(1)', opacity: 1 }]
    for (let r = 0; r < DOTS.rounds; r++) {
      const up = r * DOTS.round + DOTS.round * 0.3, down = r * DOTS.round + DOTS.round * 0.6
      if (down > T.gather - start) break             // every hop lands before the gather
      keys.push({ offset: at(up), transform: `translate(0px, -${DOTS.hop}px) scale(1)`, opacity: 1 })
      keys.push({ offset: at(down), transform: 'translate(0px, 0px) scale(1)', opacity: 1 })
    }
    keys.push({ offset: at(T.gather - start), transform: 'translate(0px, 0px) scale(1)', opacity: 1 })
    keys.push({ offset: 1, transform: `translate(${(1 - i) * DOTS.spacing}px, 0px) scale(${i === 1 ? 1.25 : 0.7})`, opacity: i === 1 ? 1 : 0 })
    d.animate(keys, { duration: len, delay: start, fill: 'forwards' })
  })
  dot1.value.animate([{ opacity: 1 }, { opacity: 0 }], { duration: 200, delay: T.open, fill: 'forwards' })
  const opening = photo.value.animate(
    [{ clipPath: `circle(${OPEN.from} at ${OPEN.at})` }, { clipPath: `circle(${OPEN.to} at ${OPEN.at})` }],
    { duration: OPEN.dur, delay: T.open, easing: OPEN.easing, fill: 'forwards' },
  )
  // Hold the last frame until the settled class is painted, then let go:
  // without the hold, one frame of the 'play' clip shows the photo shut again.
  opening.onfinish = async () => { phase.value = 'open'; await nextTick(); requestAnimationFrame(() => opening.cancel()) }
}

/* Pointer depth: the two bubbles drift apart under the cursor, each on its own
   pair of springs (x and y), so a diagonal move never desyncs. */
const springs = {
  coral: { x: 0, y: 0, vx: 0, vy: 0, tx: 0, ty: 0, depth: DEPTH.coral },
  blue:  { x: 0, y: 0, vx: 0, vy: 0, tx: 0, ty: 0, depth: DEPTH.blue },
}
let raf = 0
function aimDepth(nx, ny) {
  for (const s of Object.values(springs)) { s.tx = nx * s.depth; s.ty = ny * s.depth }
  if (!raf) raf = requestAnimationFrame(stepDepth)
}
function stepDepth() {
  let moving = false
  for (const [name, s] of Object.entries(springs)) {
    s.vx = (s.vx + (s.tx - s.x) * DEPTH.k) * DEPTH.damping
    s.vy = (s.vy + (s.ty - s.y) * DEPTH.k) * DEPTH.damping
    s.x += s.vx; s.y += s.vy
    const el = name === 'coral' ? coralLayer.value : blueLayer.value
    if (el) el.style.translate = `${s.x.toFixed(2)}px ${s.y.toFixed(2)}px`
    if (Math.abs(s.vx) + Math.abs(s.vy) > 0.01 || Math.abs(s.tx - s.x) + Math.abs(s.ty - s.y) > 0.05) moving = true
  }
  raf = moving ? requestAnimationFrame(stepDepth) : 0
}

onMounted(() => {
  if (snapshot) return                              // the static page keeps the 'wait' state
  if (reduceMotion || !('IntersectionObserver' in window)) { phase.value = 'open'; return }
  // Play when the mark comes on screen: on phones only its top edge shows
  // under the headline, so a small visible part is enough to start.
  observer = new IntersectionObserver(entries => {
    if (!entries.some(e => e.isIntersecting)) return
    observer.disconnect()
    // two frames later: the app's first full paint is done, so the arrival
    // doesn't share its opening frames with the start-up work
    requestAnimationFrame(() => requestAnimationFrame(playArrival))
  }, { threshold: 0.1 })
  observer.observe(mark.value)
})
onUnmounted(() => { cancelAnimationFrame(raf); observer?.disconnect() })

// A little word floats up as the cursor moves through the hero, a nod to
// the site's whole "conversation" idea. Throttled so it stays a garnish,
// and it clears instantly over anything with its own text (see .bubble-safe).
const wordPairs = [
  { pl: 'witaj',        en: 'hello' },
  { pl: 'dziękuję',     en: 'thank you' },
  { pl: 'proszę',       en: 'please' },
  { pl: 'przepraszam',  en: 'sorry' },
  { pl: 'dobry',        en: 'good' },
  { pl: 'piękny',       en: 'beautiful' },
  { pl: 'szkoła',       en: 'school' },
  { pl: 'książka',      en: 'book' },
  { pl: 'język',        en: 'language' },
  { pl: 'nauka',        en: 'learning' },
  { pl: 'słowo',        en: 'word' },
  { pl: 'zdanie',       en: 'sentence' },
  { pl: 'rozmowa',      en: 'conversation' },
  { pl: 'przyjaciel',   en: 'friend' },
  { pl: 'rodzina',      en: 'family' },
  { pl: 'praca',        en: 'work' },
  { pl: 'podróż',       en: 'journey' },
  { pl: 'marzenie',     en: 'dream' },
  { pl: 'sukces',       en: 'success' },
  { pl: 'pewność',      en: 'confidence' },
  { pl: 'wiedza',       en: 'knowledge' },
  { pl: 'uczyć się',    en: 'to learn' },
  { pl: 'mówić',        en: 'to speak' },
  { pl: 'słuchać',      en: 'to listen' },
  { pl: 'pisać',        en: 'to write' },
  { pl: 'czytać',       en: 'to read' },
  { pl: 'rozumieć',     en: 'to understand' },
  { pl: 'pytanie',      en: 'question' },
  { pl: 'odpowiedź',    en: 'answer' },
  { pl: 'lekcja',       en: 'lesson' },
  { pl: 'nauczyciel',   en: 'teacher' },
  { pl: 'uczeń',        en: 'student' },
  { pl: 'egzamin',      en: 'exam' },
  { pl: 'świat',        en: 'world' },
  { pl: 'czas',         en: 'time' },
  { pl: 'dom',          en: 'home' },
  { pl: 'miłość',       en: 'love' },
  { pl: 'szczęście',    en: 'happiness' },
]

const bubbles = ref([])
let nextId = 0
let lastSpawn = 0
let lastX = 0
let lastY = 0
let lastIndex = -1

function onHeroLeave() {
  bubbles.value = []
  aimDepth(0, 0)
}

function onHeroMouseMove(e) {
  if (reduceMotion) return

  const rect = e.currentTarget.getBoundingClientRect()
  aimDepth((e.clientX - rect.left) / rect.width - 0.5, (e.clientY - rect.top) / rect.height - 0.5)

  if (e.target.closest('.bubble-safe')) {
    if (bubbles.value.length) bubbles.value = []
    return
  }

  const now = Date.now()
  if (now - lastSpawn < 450) return
  if (Math.hypot(e.clientX - lastX, e.clientY - lastY) < 35) return
  lastSpawn = now
  lastX = e.clientX
  lastY = e.clientY

  let idx
  do { idx = Math.floor(Math.random() * wordPairs.length) } while (idx === lastIndex)
  lastIndex = idx
  const pair = wordPairs[idx]

  const x = e.clientX - rect.left + (Math.random() - 0.5) * 90 - 50
  const y = e.clientY - rect.top - 60

  const id = nextId++
  bubbles.value.push({ id, x, y, pl: pair.pl, en: pair.en })
  setTimeout(() => { bubbles.value = bubbles.value.filter(b => b.id !== id) }, 2500)
}
</script>

<style scoped>
/* The hero owns the first screen: viewport height minus the sticky header.
   min-height (not height) so short viewports still fit the content. */
.hero {
  display: flex; flex-direction: column; justify-content: center;
  min-height: calc(100vh - var(--header-h)); min-height: calc(100dvh - var(--header-h));
}
.hero-grid {
  width: 100%;
  display: grid; align-items: center;
  grid-template-columns: minmax(0, 0.92fr) minmax(0, 1.08fr);
  gap: clamp(2rem, 4vw, 4rem);
  padding-block: 2rem 3rem;
}

/* ── Copy ── */
.hero-title {
  font-weight: 500;
  font-size: clamp(3rem, 5.6vw, 5rem);
  line-height: 0.98; letter-spacing: -0.03em;
  color: var(--walnut);
}
.hero-sub { margin-top: 1.5rem; max-width: 36rem; font-size: 1.125rem; line-height: 1.6; color: var(--ink-soft); }
.hero-actions { margin-top: 2rem; }
.hero-facts { margin-top: 2.5rem; display: grid; grid-template-columns: repeat(3, auto); justify-content: start; gap: 2.5rem; }
.hero-facts__num { display: block; font-size: 1.75rem; line-height: 1; color: var(--terra-deep); }
.hero-facts__label { display: block; margin-top: 0.25rem; font-size: 0.8125rem; line-height: 1.3; color: var(--ink-mute); }
/* the rating links to its source: the label reads as a link, the figure stays a figure */
.hero-facts__link { display: block; }
.hero-facts__link .hero-facts__label { text-decoration: underline; text-decoration-color: color-mix(in oklch, var(--ink-mute) 45%, transparent); text-underline-offset: 3px; transition: color .15s ease, text-decoration-color .15s ease; }
@media (hover: hover) and (pointer: fine) {
  .hero-facts__link:hover .hero-facts__label { color: var(--ink); text-decoration-color: currentColor; }
}

/* ── The mark. Every position below is the logo geometry from the SVG
      viewBox (-20 -20 540 640), turned into percentages of the box. ── */
.mark { position: relative; width: 100%; max-width: 680px; justify-self: end; aspect-ratio: 540 / 640; }
.mark-layer { position: absolute; inset: 0; }
.mark-layer--coral { transform-origin: 27.8% 67.2%; }   /* the coral tail tip: it grows out of its tail */
.mark-layer--blue  { transform-origin: 56.7% 96.6%; }   /* the blue tail tip */
.mark-svg { position: absolute; inset: 0; width: 100%; height: 100%; overflow: visible; }
.mark-photo {
  position: absolute;
  left: 33.33%; top: 20.31%; width: 61.11%; height: 65.63%;   /* 10 units inside the blue rect: x160 y110 w330 h420 */
  border-radius: 18.79% / 14.76%;                              /* rx 62, concentric with the rect's rx 72 */
  object-fit: cover; object-position: 50% 34%;                 /* face and hands lead; as little laptop as the crop allows */
}
.mark-dots { fill: var(--linen); }
.mark-dots circle { transform-box: fill-box; transform-origin: 50% 50%; }
.hero--wait .mark-layer { opacity: 0; }                                  /* nothing there before the arrival */
.hero--wait .mark-photo, .hero--play .mark-photo { clip-path: circle(4% at 50% 43%); }   /* closed to the middle dot */
.hero--open .mark-dots { display: none; }

@media (max-width: 719.9px) {
  .hero-grid { grid-template-columns: minmax(0, 1fr); padding-top: 1.5rem; }
  .mark { justify-self: center; max-width: 440px; }
  .hero-facts { gap: 1.25rem; grid-template-columns: repeat(3, minmax(0, 1fr)); }
}

@media (prefers-reduced-motion: reduce) {
  .mark .mark-dots { display: none; }
  .hero .mark-layer { opacity: 1; }
  .hero .mark-photo { clip-path: none; }
}

/* ── Mouse-trail word bubbles: a hero-only aside, never over text ── */
.word-bubbles { position: absolute; inset: 0; pointer-events: none; z-index: 30; }
.word-bubble {
  position: absolute;
  background: var(--surface);
  border-radius: var(--radius-bubble);
  padding: 0.5rem 1rem;
  box-shadow: var(--shadow-float);
  text-align: center;
  white-space: nowrap;
  animation: bubbleFloat 2.5s var(--ease-out) forwards;
}
.word-bubble::after {
  content: '';
  position: absolute; bottom: -8px; left: 50%; transform: translateX(-50%);
  width: 0; height: 0;
  border-left: 8px solid transparent; border-right: 8px solid transparent;
  border-top: 8px solid var(--surface);
}
.bubble-pl { display: block; font-size: 0.75rem; color: var(--ink-mute); }
.bubble-en { display: block; font-size: 1rem; font-weight: 500; color: var(--ink); font-family: var(--font-display); }

@keyframes bubbleFloat {
  0%   { opacity: 0; transform: translateY(0)     scale(0.95); }
  18%  { opacity: 1; transform: translateY(-10px) scale(1);   }
  75%  { opacity: 1; transform: translateY(-22px) scale(1);   }
  100% { opacity: 0; transform: translateY(-40px) scale(0.95); }
}

/* forced early exit (cursor reached text): a quick fade, not the full float */
.bubble-pop-leave-active {
  animation: none;   /* the base float animation would otherwise keep controlling
                         opacity/transform and mask this quick exit entirely */
  transition: opacity .15s ease, transform .15s ease;
}
.bubble-pop-leave-to { opacity: 0; transform: translateY(-6px) scale(0.92); }

@media (prefers-reduced-motion: reduce) {
  .word-bubbles { display: none; }
}
</style>
