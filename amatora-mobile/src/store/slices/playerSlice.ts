import { createSlice, PayloadAction } from '@reduxjs/toolkit';
import { PlayerState, Track } from '../../types';

const initialState: PlayerState = {
  currentTrack: null,
  isPlaying: false,
  isLoading: false,
  duration: 0,
  position: 0,
  queue: [],
  currentIndex: 0,
};

const playerSlice = createSlice({
  name: 'player',
  initialState,
  reducers: {
    setCurrentTrack: (state, action: PayloadAction<Track>) => {
      state.currentTrack = action.payload;
    },
    setIsPlaying: (state, action: PayloadAction<boolean>) => {
      state.isPlaying = action.payload;
    },
    setIsLoading: (state, action: PayloadAction<boolean>) => {
      state.isLoading = action.payload;
    },
    setDuration: (state, action: PayloadAction<number>) => {
      state.duration = action.payload;
    },
    setPosition: (state, action: PayloadAction<number>) => {
      state.position = action.payload;
    },
    setQueue: (state, action: PayloadAction<Track[]>) => {
      state.queue = action.payload;
    },
    setCurrentIndex: (state, action: PayloadAction<number>) => {
      state.currentIndex = action.payload;
      if (state.queue[action.payload]) {
        state.currentTrack = state.queue[action.payload];
      }
    },
    addToQueue: (state, action: PayloadAction<Track>) => {
      state.queue.push(action.payload);
    },
    removeFromQueue: (state, action: PayloadAction<number>) => {
      state.queue.splice(action.payload, 1);
      if (state.currentIndex >= action.payload && state.currentIndex > 0) {
        state.currentIndex -= 1;
      }
    },
    nextTrack: (state) => {
      if (state.currentIndex < state.queue.length - 1) {
        state.currentIndex += 1;
        state.currentTrack = state.queue[state.currentIndex];
        state.position = 0;
      }
    },
    previousTrack: (state) => {
      if (state.currentIndex > 0) {
        state.currentIndex -= 1;
        state.currentTrack = state.queue[state.currentIndex];
        state.position = 0;
      }
    },
    clearPlayer: (state) => {
      state.currentTrack = null;
      state.isPlaying = false;
      state.isLoading = false;
      state.duration = 0;
      state.position = 0;
      state.queue = [];
      state.currentIndex = 0;
    },
  },
});

export const {
  setCurrentTrack,
  setIsPlaying,
  setIsLoading,
  setDuration,
  setPosition,
  setQueue,
  setCurrentIndex,
  addToQueue,
  removeFromQueue,
  nextTrack,
  previousTrack,
  clearPlayer,
} = playerSlice.actions;

export default playerSlice.reducer;