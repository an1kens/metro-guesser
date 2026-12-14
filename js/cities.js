// One entry per city. A city with `ready:false` shows as a plain grey stamp.

// Every stamp shares one layout; a city brings its own words, colours and landmark.
// tall: how much the English name is stretched upwards, so long names still fill the space.
const stamp = c => `
      <text transform="translate(26 ${c.big.y}) scale(1 ${c.big.tall})" font-family="Anton" font-size="${c.big.size}" textLength="240" lengthAdjust="spacingAndGlyphs" fill="${c.ink}">${c.name.toUpperCase()}</text>
      <rect x="26" y="118" width="240" height="5" fill="${c.ink}"/>
      <text x="26" y="${c.local.y}" font-family="${c.font}" font-weight="${c.weight || 400}" font-size="${c.local.size}" textLength="240" lengthAdjust="spacingAndGlyphs" fill="${c.ink}">${c.local.text}</text>
      <rect x="278" y="28" width="96" height="160" fill="${c.pop}"/>
      <g fill="${c.paper}"><circle cx="298" cy="50" r="10"/><circle cx="298" cy="74" r="10"/><circle cx="298" cy="98" r="10"/></g>
      <rect x="26" y="198" width="348" height="262" fill="${c.pop}"/>
      ${c.sky}
      <rect x="26" y="470" width="226" height="82" fill="${c.ink}"/>
      <text x="40" y="509" font-family="${c.font}" font-weight="${c.weight || 400}" font-size="${c.place.size}" fill="${c.paper}">${c.place.text}</text>
      <text x="40" y="539" font-family="Anton" font-size="20" letter-spacing="1.5" fill="${c.paper}">${c.place.english}</text>
      <g fill="${c.pop}"><circle cx="280" cy="489" r="11"/><circle cx="312" cy="489" r="11"/><circle cx="344" cy="489" r="11"/></g>
      <rect x="264" y="512" width="110" height="40" fill="${c.pop}"/>`;

// The collage slots: wheels a-d, food at the top left and right, a shop bottom left, a street bottom right, and something riding in front.
const collage = (dir, left, right, street, ride) => `${['a', 'b', 'b', 'a'].map((w, i) => `<img class="w${'abcd'[i]}" src="${dir}wheel-${w}.svg" alt="">`).join('')}
      <i class="strip t"></i>
      <img class="food-l cut" src="${dir}${left}.webp" alt=""><img class="food-r cut" src="${dir}${right}" alt="">
      <div class="shop cut-line" data-svg="${dir}bookshop.svg"></div><div class="street cut-line" data-svg="${dir}${street}.svg"></div>
      <i class="strip b"></i><img class="ride cut" src="${dir}${ride}.webp" alt="">`;

const CITIES = {
  delhi: {
    name: 'Delhi', ready: true, ink: '#c81f24', pop: '#f0742a', paper: '#fff3d6', font: 'Rozha One',
    big: { y: 109, size: 93, tall: 1 }, local: { text: 'दिल्ली', y: 183, size: 64 },
    place: { text: 'इंडिया गेट', size: 31, english: 'INDIA GATE' },
    sky: `<circle cx="200" cy="330" r="112" fill="#fff3d6"/><image href="art/delhi/gate.webp" x="104" y="226" width="192" height="234" preserveAspectRatio="xMidYMax meet"/>`,
    collage: collage('art/delhi/', 'chole', 'golgappe.webp', 'chowk', 'rickshaw'),
  },
  mumbai: {
    name: 'Mumbai', ready: true, ink: '#18468c', pop: '#4db3a4', paper: '#fff5e0', font: 'Rozha One',
    big: { y: 109, size: 84, tall: 1.1 }, local: { text: 'मुंबई', y: 177, size: 62 },
    place: { text: 'गेटवे ऑफ इंडिया', size: 25, english: 'GATEWAY OF INDIA' },
    sky: `<circle cx="200" cy="336" r="122" fill="#fff5e0"/><image href="art/mumbai/gateway.webp" x="38" y="226" width="324" height="234" preserveAspectRatio="xMidYMax meet"/>`,
    collage: collage('art/mumbai/', 'vadapav', 'reel.svg', 'seaside', 'cycle'),
  },
  bengaluru: {
    name: 'Bengaluru', ready: true, ink: '#14583b', pop: '#ee7ba0', paper: '#fff4de', font: 'Noto Serif Kannada', weight: 900,
    big: { y: 109, size: 62, tall: 1.5 }, local: { text: 'ಬೆಂಗಳೂರು', y: 174, size: 54 },
    place: { text: 'ವಿಧಾನ ಸೌಧ', size: 27, english: 'VIDHANA SOUDHA' },
    sky: `<circle cx="200" cy="336" r="122" fill="#fff4de"/><image href="art/bengaluru/soudha.webp" x="40" y="226" width="320" height="234" preserveAspectRatio="xMidYMax meet"/>`,
    collage: collage('art/bengaluru/', 'dosa', 'coffee.webp', 'traffic', 'auto'),
  },
  hyderabad: {
    name: 'Hyderabad', ready: true, ink: '#863c1a', pop: '#d5a040', paper: '#f7eacc', font: 'Noto Serif Telugu', weight: 900,
    big: { y: 109, size: 62, tall: 1.5 }, local: { text: 'హైదరాబాద్', y: 170, size: 46 },
    place: { text: 'చార్మినార్', size: 27, english: 'CHARMINAR' },
    sky: `<circle cx="200" cy="330" r="112" fill="#f7eacc"/><image href="art/hyderabad/charminar.webp" x="100" y="212" width="200" height="248" preserveAspectRatio="xMidYMax meet"/>`,
    collage: collage('art/hyderabad/', 'biryani', 'chai.webp', 'hoarding', 'pearls'),
  },
};

// The joke shown for each band of scores: [highest score in the band, joke]. Empty = grey placeholder.
const JOKES = [
  [20, 'that was abysmal, are you sure you know your city?'],
  [40, 'you take autos everywhere, don’t you?'],
  [60, 'you’d get there, but you’d miss the movie'],
  [80, 'not bad, you only got lost twice'],
  [95, 'ok show-off, we get it, you take the metro'],
  [100, 'do you live on this train?'],
];
