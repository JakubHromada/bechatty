<template>
  <!-- Inline Font Awesome 6 icon: 1em tall, its own width, same baseline as the icon font had -->
  <svg class="icon" :class="{ 'icon--spin': spin }" :viewBox="`0 0 ${w} ${h}`" :width="`${(w / h).toFixed(4)}em`" height="1em"
       fill="currentColor" aria-hidden="true" focusable="false"><path :d="d" /></svg>
</template>

<script setup>
import { computed } from 'vue'
import {
  faArrowRight, faStar, faPhone, faLayerGroup, faEnvelope, faChevronDown, faUserGroup, faXmark,
  faSpinner, faPlus, faPaperPlane, faLaptop, faLanguage, faGraduationCap, faFileLines, faComments,
  faClock, faCheck, faChalkboardUser, faCertificate, faBuilding, faBookOpen, faBars,
} from '@fortawesome/free-solid-svg-icons'
import { faInstagram, faFacebook } from '@fortawesome/free-brands-svg-icons'

const icons = {
  'arrow-right': faArrowRight, star: faStar, phone: faPhone, 'layer-group': faLayerGroup,
  envelope: faEnvelope, 'chevron-down': faChevronDown, 'user-group': faUserGroup, xmark: faXmark,
  spinner: faSpinner, plus: faPlus, 'paper-plane': faPaperPlane, laptop: faLaptop, language: faLanguage,
  'graduation-cap': faGraduationCap, 'file-lines': faFileLines, comments: faComments, clock: faClock,
  check: faCheck, 'chalkboard-user': faChalkboardUser, certificate: faCertificate, building: faBuilding,
  'book-open': faBookOpen, bars: faBars, instagram: faInstagram, facebook: faFacebook,
}

const props = defineProps({ name: { type: String, required: true }, spin: Boolean })
const icon = computed(() => icons[props.name].icon)
const w = computed(() => icon.value[0])
const h = computed(() => icon.value[1])
const d = computed(() => icon.value[4])
</script>

<style>
.icon { display: inline-block; vertical-align: -0.125em; overflow: visible; flex-shrink: 0; }
.icon--spin { animation: icon-spin 2s linear infinite; }
@keyframes icon-spin { to { transform: rotate(360deg); } }
@media (prefers-reduced-motion: reduce) { .icon--spin { animation: none; } }
</style>
