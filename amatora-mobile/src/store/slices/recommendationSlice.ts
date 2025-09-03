import { createSlice, PayloadAction } from '@reduxjs/toolkit';
import { Track } from '../../types';

interface RecommendationState {
  tracks: Track[];
  isLoading: boolean;
  cursor: string | null;
  hasMore: boolean;
  error: string | null;
}

const initialState: RecommendationState = {
  tracks: [],
  isLoading: false,
  cursor: null,
  hasMore: true,
  error: null,
};

const recommendationSlice = createSlice({
  name: 'recommendations',
  initialState,
  reducers: {
    setLoading: (state, action: PayloadAction<boolean>) => {
      state.isLoading = action.payload;
    },
    setTracks: (state, action: PayloadAction<Track[]>) => {
      state.tracks = action.payload;
    },
    appendTracks: (state, action: PayloadAction<Track[]>) => {
      state.tracks.push(...action.payload);
    },
    setCursor: (state, action: PayloadAction<string | null>) => {
      state.cursor = action.payload;
    },
    setHasMore: (state, action: PayloadAction<boolean>) => {
      state.hasMore = action.payload;
    },
    setError: (state, action: PayloadAction<string | null>) => {
      state.error = action.payload;
    },
    clearRecommendations: (state) => {
      state.tracks = [];
      state.cursor = null;
      state.hasMore = true;
      state.error = null;
    },
    removeTrack: (state, action: PayloadAction<string>) => {
      state.tracks = state.tracks.filter(track => track.id !== action.payload);
    },
  },
});

export const {
  setLoading,
  setTracks,
  appendTracks,
  setCursor,
  setHasMore,
  setError,
  clearRecommendations,
  removeTrack,
} = recommendationSlice.actions;

export default recommendationSlice.reducer;