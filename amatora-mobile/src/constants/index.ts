export const API_BASE_URL = __DEV__ 
  ? 'http://localhost:8000' 
  : 'https://api.amatora.com';

export const COLORS = {
  PRIMARY: '#1DB954',
  SECONDARY: '#191414',
  BACKGROUND: '#000000',
  SURFACE: '#121212',
  TEXT_PRIMARY: '#FFFFFF',
  TEXT_SECONDARY: '#B3B3B3',
  ACCENT: '#1ED760',
  ERROR: '#E22134',
  WARNING: '#FF9500',
  SUCCESS: '#1DB954',
} as const;

export const SPACING = {
  XS: 4,
  SM: 8,
  MD: 16,
  LG: 24,
  XL: 32,
  XXL: 48,
} as const;

export const TYPOGRAPHY = {
  SIZES: {
    XS: 12,
    SM: 14,
    MD: 16,
    LG: 18,
    XL: 24,
    XXL: 32,
  },
  WEIGHTS: {
    REGULAR: '400',
    MEDIUM: '500',
    SEMIBOLD: '600',
    BOLD: '700',
  },
} as const;

export const AUDIO_CONSTANTS = {
  PREVIEW_DURATION: 30000, // 30 seconds
  FADE_DURATION: 300,
  MIN_PLAY_DURATION: 3000, // 3 seconds to count as played
} as const;

export const RECOMMENDATION_CONSTANTS = {
  FEED_LIMIT: 20,
  PREFETCH_THRESHOLD: 5,
  CACHE_DURATION: 300000, // 5 minutes
} as const;