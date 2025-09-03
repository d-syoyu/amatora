export interface Track {
  id: string;
  title: string;
  artist: string;
  artistId: string;
  url: string;
  artwork?: string;
  duration?: number;
  bpm?: number;
  key?: string;
  tags?: string[];
  genre?: string;
  isOriginal?: boolean;
  isPublic?: boolean;
  playCount?: number;
  likeCount?: number;
  createdAt?: string;
}

export interface User {
  id: string;
  email: string;
  role: 'listener' | 'artist' | 'admin';
  preferences: Record<string, any>;
  deviceTokens: string[];
  isActive: boolean;
  createdAt: string;
  updatedAt: string;
}

export interface PlayLog {
  id: string;
  userId: string;
  trackId: string;
  sessionId: string;
  playedDuration: number;
  completed: boolean;
  liked: boolean;
  saved: boolean;
  skipped: boolean;
  recommendationReason?: string;
  context?: Record<string, any>;
  createdAt: string;
}

export interface RecommendationResponse {
  tracks: Track[];
  cursor?: string;
  hasMore: boolean;
}

export interface AuthState {
  user: User | null;
  token: string | null;
  isAuthenticated: boolean;
  isLoading: boolean;
}

export interface PlayerState {
  currentTrack: Track | null;
  isPlaying: boolean;
  isLoading: boolean;
  duration: number;
  position: number;
  queue: Track[];
  currentIndex: number;
}