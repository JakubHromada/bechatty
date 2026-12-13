<template>
  <section id="faq" class="py-24 bg-linen" aria-labelledby="faq-heading">
    <div class="section-wrap">

      <div class="q-head" v-reveal>
        <h2 id="faq-heading" class="text-ink">{{ t('Questions before you start', 'Pytania przed startem') }}<span class="q">?</span></h2>
      </div>

      <!-- Every answer is on the page, no clicks: the facts people ask before booking -->
      <dl class="faq mt-12">
        <div v-for="(item, i) in faq" :key="i" class="faq-item" v-reveal>
          <dt class="faq-q">{{ t(item.en.q, item.pl.q) }}</dt>
          <dd class="faq-a">{{ t(item.en.a, item.pl.a) }}</dd>
        </div>
      </dl>

      <div class="mt-12" v-reveal>
        <a href="#contact" class="btn-primary">
          {{ t('Ask me anything else', 'Zapytaj o coś innego') }}
          <Icon name="arrow-right" class="text-[0.8em]" />
        </a>
      </div>

    </div>
  </section>
</template>

<script setup>
import { useLanguage } from '../composables/useLanguage'

const { t } = useLanguage()

// Facts only from the rest of the page (prices, lengths, exams, formats, qualifications).
// \u2011 is a non-breaking hyphen, so "e-korepetycje.net" never splits across lines.
const faq = [
  {
    pl: { q: 'Ile kosztuje lekcja?',
          a: 'Cena zależy od rodzaju zajęć i formy. Angielski kompleksowo (55 minut): 120 zł indywidualnie, 85 zł w parach, 65 zł w kameralnej grupie. Angielski w praktyce (30 minut): 75 zł indywidualnie, 50 zł w parach. Przygotowanie do egzaminów (55 minut): od 75 zł do 150 zł, zależnie od egzaminu i formy.' },
    en: { q: 'How much does a lesson cost?',
          a: 'The price depends on the type of class and the format. Comprehensive English (55 minutes): 120 zł individual, 85 zł in pairs, 65 zł in a small group. English in Practice (30 minutes): 75 zł individual, 50 zł in pairs. Exam preparation (55 minutes): from 75 zł to 150 zł, depending on the exam and the format.' },
  },
  {
    pl: { q: 'Jak długo trwa lekcja?',
          a: 'Lekcja angielskiego kompleksowego i lekcja przygotowująca do egzaminu trwa 55 minut. Lekcja w ramach Angielskiego w praktyce trwa 30 minut.' },
    en: { q: 'How long is a lesson?',
          a: 'A Comprehensive English lesson and an exam preparation lesson last 55 minutes. An English in Practice lesson lasts 30 minutes.' },
  },
  {
    pl: { q: 'Do jakich egzaminów przygotowujesz?',
          a: 'Do egzaminu ósmoklasisty, matury podstawowej i rozszerzonej oraz egzaminów Cambridge: B2 First i C1 Advanced.' },
    en: { q: 'Which exams do you prepare for?',
          a: 'The 8th-grade exam, the Matura (basic and extended) and the Cambridge exams: B2 First and C1 Advanced.' },
  },
  {
    pl: { q: 'Dla kogo są zajęcia?',
          a: 'Dla młodzieży i dorosłych: zarówno do egzaminów, jak i do swobodnej rozmowy po angielsku.' },
    en: { q: 'Who are the lessons for?',
          a: 'Teenagers and adults: for exams as well as for speaking English with confidence.' },
  },
  {
    pl: { q: 'Czy lekcje są tylko online?',
          a: 'Tak. Zajęcia odbywają się online, przez wygodną platformę, bez dojazdów i wychodzenia z domu.' },
    en: { q: 'Are the lessons online only?',
          a: 'Yes. Lessons take place online via a convenient platform, with no commuting and no need to leave home.' },
  },
  {
    pl: { q: 'Czy mogę się uczyć w parze lub w grupie?',
          a: 'Tak. Angielski kompleksowo: indywidualnie, w parach lub w kameralnych grupach. Przygotowanie do egzaminów i Angielski w praktyce: indywidualnie lub w parach.' },
    en: { q: 'Can I learn in a pair or a group?',
          a: 'Yes. Comprehensive English: individual, in pairs or in small groups. Exam preparation and English in Practice: individual or in pairs.' },
  },
  {
    pl: { q: 'Jakie masz kwalifikacje?',
          a: 'Ukończyłam filologię angielską w Krakowie, tytuł magistra zdobyłam na Uniwersytecie w Bournemouth w Wielkiej Brytanii, mam certyfikat TEFL (Brighton) i kurs pedagogiczny. Uczę od ponad 10 lat, pracowałam z ponad 250 uczniami, a na e\u2011korepetycje.net mam ocenę 5.0.' },
    en: { q: 'What are your qualifications?',
          a: 'I graduated in English Philology in Kraków, earned my Master\'s degree at Bournemouth University in the UK, and hold a TEFL certificate (Brighton) and a teaching qualification. I have taught for over 10 years, worked with over 250 students, and have a 5.0 rating on e\u2011korepetycje.net.' },
  },
]
</script>

<style scoped>
/* Two columns of question-and-answer pairs, ruled apart like the price board */
.faq { display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); column-gap: clamp(2rem, 5vw, 4.5rem); }
.faq-item { padding-block: 1.5rem; border-top: 1.5px solid var(--rule); }
.faq-q {
  font-family: var(--font-display); font-optical-sizing: auto;
  font-size: 1.35rem; font-weight: 560; line-height: 1.25; letter-spacing: -0.01em;
  color: var(--ink);
}
.faq-a { margin-top: 0.6rem; color: var(--ink-soft); line-height: 1.65; max-width: 56ch; }
@media (max-width: 767.9px) {
  .faq { grid-template-columns: minmax(0, 1fr); }
}
</style>
