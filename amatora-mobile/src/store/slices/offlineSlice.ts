import { createSlice, PayloadAction } from '@reduxjs/toolkit';
import { Track, PlayLog } from '../../types';

interface OfflineState {
  isOnline: boolean;
  downloadedTracks: Track[];
  pendingUploads: any[];
  pendingPlayLogs: PlayLog[];
  syncInProgress: boolean;
  lastSyncTime: string | null;
}

const initialState: OfflineState = {
  isOnline: true,
  downloadedTracks: [],
  pendingUploads: [],
  pendingPlayLogs: [],
  syncInProgress: false,
  lastSyncTime: null,
};

const offlineSlice = createSlice({
  name: 'offline',
  initialState,
  reducers: {
    setOnlineStatus: (state, action: PayloadAction<boolean>) => {
      state.isOnline = action.payload;
    },
    addDownloadedTrack: (state, action: PayloadAction<Track>) => {
      const exists = state.downloadedTracks.find(t => t.id === action.payload.id);
      if (!exists) {
        state.downloadedTracks.push(action.payload);
      }
    },
    removeDownloadedTrack: (state, action: PayloadAction<string>) => {
      state.downloadedTracks = state.downloadedTracks.filter(
        track => track.id !== action.payload
      );
    },
    addPendingUpload: (state, action: PayloadAction<any>) => {
      state.pendingUploads.push(action.payload);
    },
    removePendingUpload: (state, action: PayloadAction<string>) => {
      state.pendingUploads = state.pendingUploads.filter(
        upload => upload.id !== action.payload
      );
    },
    addPendingPlayLog: (state, action: PayloadAction<PlayLog>) => {
      state.pendingPlayLogs.push(action.payload);
    },
    clearPendingPlayLogs: (state) => {
      state.pendingPlayLogs = [];
    },
    setSyncInProgress: (state, action: PayloadAction<boolean>) => {
      state.syncInProgress = action.payload;
    },
    setLastSyncTime: (state, action: PayloadAction<string>) => {
      state.lastSyncTime = action.payload;
    },
  },
});

export const {
  setOnlineStatus,
  addDownloadedTrack,
  removeDownloadedTrack,
  addPendingUpload,
  removePendingUpload,
  addPendingPlayLog,
  clearPendingPlayLogs,
  setSyncInProgress,
  setLastSyncTime,
} = offlineSlice.actions;

export default offlineSlice.reducer;