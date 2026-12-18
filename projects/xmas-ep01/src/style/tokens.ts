// EP.01 art-direction tokens. Approved values only; change here, never inline.
export const VIDEO = {width: 3840, height: 2160, fps: 30, durationTarget: '13:40'} as const;

// Series palette (Style Guide §Color). Sampled from the approved Scene 01 art,
// except dustyPink and mutedPurple: new proposals, not in Scene 01 yet.
export const PALETTE = {
  christmasRed: '#b8232f',
  burgundy: '#7a1e2b',
  forestGreen: '#1f4a3a',
  vintageGold: '#c99a4a',
  warmIvory: '#f4ece2',
  dustyPink: '#e8a7b4',
  mutedPurple: '#8a78b8',
  midnightBlue: '#121a33',
  snowWhite: '#eef1f6',
} as const;

// Semantic Color Matching for subtitles: one color per word group, shared by hanzi / pinyin / Thai phonetic.
export const SEMANTIC = {
  person: '#c9b6ff',  // 我 你 他 — muted purple, lifted for dark backgrounds
  feel: '#f6a9bf',    // 喜欢 想要 漂亮 — dusty pink
  thing: '#9edcb0',   // 礼物 手机 钱 — forest green, lifted
  place: '#9cc8ff',   // 这里 店 家 — midnight-sky blue
  accent: '#f2c46d',  // 哇 当然 可是 measure words — vintage gold
  grammar: '#efe4cf', // 吗 了 什么 没有 — warm ivory (neutral)
} as const;
export type SemanticKey = keyof typeof SEMANTIC;

export const FONTS = {
  hanzi: {family: 'EP Hanzi', file: 'fonts/NotoSansSC-Bold.ttf', weight: '700'},
  pinyin: {family: 'EP Pinyin', file: 'fonts/NotoSans-SemiBold.ttf', weight: '600'},
  thai: {family: 'EP Thai', file: 'fonts/NotoSansThai-Medium.ttf', weight: '500'},
  thaiBold: {family: 'EP Thai Bold', file: 'fonts/NotoSansThai-Bold.ttf', weight: '700'},
} as const;

// Subtitle sizes at 3840×2160. Hanzi is always the largest line.
export const SUBTITLE = {
  bottom: 96, hanzi: 112, pinyin: 60, thaiPhonetic: 58, thai: 64, gap: 10,
  translationColor: '#ffffff',
} as const;
