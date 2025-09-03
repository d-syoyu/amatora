# Amatora モバイルアプリ - Claude Code向け技術仕様書

## プロジェクト概要
**プロジェクト名**: Amatora Mobile  
**目的**: インディー音楽発見モバイルアプリ（素人音楽家の楽曲推薦システム）  
**プラットフォーム**: iOS & Android (React Native)

---

## 技術スタック構成

### モバイルアプリ (Frontend)
```json
{
  "platform": "React Native + Expo SDK 49+",
  "language": "TypeScript",
  "stateManagement": "Redux Toolkit + RTK Query",
  "navigation": "@react-navigation/native v6",
  "audio": [
    "expo-av",
    "react-native-track-player"
  ],
  "ui": [
    "react-native-elements",
    "react-native-vector-icons",
    "react-native-gesture-handler",
    "react-native-reanimated"
  ],
  "storage": [
    "@react-native-async-storage/async-storage",
    "expo-file-system",
    "expo-sqlite"
  ],
  "media": [
    "expo-document-picker",
    "expo-image-picker",
    "expo-media-library"
  ],
  "notifications": "expo-notifications",
  "networking": [
    "axios",
    "@tanstack/react-query"
  ]
}
```

### バックエンドAPI (Backend)
```python
# requirements.txt
fastapi==0.104.1
uvicorn[standard]==0.24.0
sqlalchemy==2.0.23
psycopg2-binary==2.9.9
alembic==1.12.1
redis==5.0.1
python-jose[cryptography]==3.3.0
passlib[bcrypt]==1.7.4
python-multipart==0.0.6
openl3==0.4.1
faiss-cpu==1.7.4
librosa==0.10.1
numpy==1.24.3
pydantic==2.5.0
python-dotenv==1.0.0
celery==5.3.4
firebase-admin==6.2.0  # プッシュ通知
```

### データベース・インフラ
```yaml
# docker-compose.mobile.yml
version: '3.8'
services:
  # PostgreSQL - メインデータベース
  db:
    image: postgres:15
    environment:
      POSTGRES_DB: amatora_mobile
      POSTGRES_USER: amatora_user
      POSTGRES_PASSWORD: ${DB_PASSWORD}
    volumes:
      - postgres_data:/var/lib/postgresql/data
    ports:
      - "5432:5432"

  # Redis - キャッシュ・セッション・ジョブキュー
  redis:
    image: redis:7-alpine
    ports:
      - "6379:6379"

  # FastAPI バックエンド
  api:
    build: ./backend
    ports:
      - "8000:8000"
    environment:
      DATABASE_URL: postgresql://amatora_user:${DB_PASSWORD}@db:5432/amatora_mobile
      REDIS_URL: redis://redis:6379
      FCM_CREDENTIALS_PATH: /app/fcm-credentials.json
    depends_on:
      - db
      - redis

  # Celery Worker - 音響処理
  worker:
    build: ./backend
    command: celery -A app.worker worker --loglevel=info
    environment:
      DATABASE_URL: postgresql://amatora_user:${DB_PASSWORD}@db:5432/amatora_mobile
      REDIS_URL: redis://redis:6379
    depends_on:
      - db
      - redis
```

---

## プロジェクト構造

### モバイルアプリ構造
```
amatora-mobile/
├── package.json
├── app.json                 # Expo設定
├── babel.config.js
├── metro.config.js
├── src/
│   ├── components/          # 再利用可能コンポーネント
│   │   ├── common/          # 共通UI (Button, Input, etc.)
│   │   ├── player/          # 音楽プレーヤー関連
│   │   ├── feed/            # 推薦フィード関連
│   │   └── upload/          # アップロード関連
│   ├── screens/             # 画面コンポーネント
│   │   ├── auth/            # 認証画面
│   │   ├── home/            # ホーム・推薦フィード
│   │   ├── player/          # 音楽プレーヤー
│   │   ├── upload/          # 楽曲アップロード
│   │   ├── profile/         # プロフィール・設定
│   │   └── onboarding/      # オンボーディング
│   ├── navigation/          # ナビゲーション設定
│   │   ├── AppNavigator.tsx
│   │   ├── TabNavigator.tsx
│   │   └── StackNavigator.tsx
│   ├── services/            # ビジネスロジック・API
│   │   ├── api/             # バックエンドAPI通信
│   │   ├── audio/           # 音声処理・再生
│   │   ├── offline/         # オフライン機能
│   │   ├── storage/         # ローカルストレージ
│   │   └── notifications/   # プッシュ通知
│   ├── store/               # Redux設定
│   │   ├── slices/          # Redux Toolkit slices
│   │   └── index.ts
│   ├── hooks/               # カスタムフック
│   ├── utils/               # ユーティリティ関数
│   ├── types/               # TypeScript型定義
│   └── constants/           # 定数定義
├── assets/                  # 画像・音声・フォント
└── __tests__/              # テストファイル
```

### バックエンド構造
```
backend/
├── app/
│   ├── __init__.py
│   ├── main.py              # FastAPIアプリケーション
│   ├── config.py            # 設定
│   ├── database.py          # DB接続
│   ├── models/              # SQLAlchemyモデル
│   │   ├── __init__.py
│   │   ├── user.py          # ユーザーモデル
│   │   ├── track.py         # 楽曲モデル
│   │   ├── artist.py        # アーティストモデル
│   │   └── play_log.py      # 再生ログモデル
│   ├── schemas/             # Pydanticスキーマ
│   ├── routers/             # APIエンドポイント
│   │   ├── __init__.py
│   │   ├── auth.py          # 認証API
│   │   ├── tracks.py        # 楽曲API
│   │   ├── recommendations.py # 推薦API
│   │   ├── mobile.py        # モバイル専用API
│   │   └── upload.py        # アップロードAPI
│   ├── services/            # ビジネスロジック
│   │   ├── __init__.py
│   │   ├── auth_service.py  # 認証サービス
│   │   ├── recommendation_engine.py # 推薦エンジン
│   │   ├── audio_processor.py # 音響処理
│   │   ├── mobile_optimizer.py # モバイル最適化
│   │   └── notification_service.py # 通知サービス
│   ├── utils/               # ユーティリティ
│   ├── worker.py            # Celeryワーカー設定
│   └── tasks/               # バックグラウンドタスク
├── requirements.txt
├── Dockerfile
├── alembic/                 # データベースマイグレーション
├── tests/
└── scripts/                 # 運用スクリプト
```

---

## データベース設計

### SQLAlchemyモデル定義
```python
# app/models/user.py
from sqlalchemy import Column, String, DateTime, Boolean, JSON
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.ext.declarative import declarative_base
import uuid
from datetime import datetime

Base = declarative_base()

class User(Base):
    __tablename__ = "users"
    
    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    email = Column(String(255), unique=True, nullable=False)
    hashed_password = Column(String(255))
    role = Column(String(20), default="listener")  # listener, artist, admin
    preferences = Column(JSON, default={})  # 音楽嗜好データ
    device_tokens = Column(JSON, default=[])  # FCMトークン
    is_active = Column(Boolean, default=True)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

# app/models/track.py
class Track(Base):
    __tablename__ = "tracks"
    
    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    artist_id = Column(UUID(as_uuid=True), ForeignKey("artists.id"))
    title = Column(String(255), nullable=False)
    bpm = Column(Integer)
    key = Column(String(10))
    tags = Column(ARRAY(String))
    genre = Column(String(100))
    duration = Column(Integer)  # 秒
    file_size = Column(Integer)  # バイト
    audio_url = Column(String(500))
    artwork_url = Column(String(500))
    waveform_data = Column(JSON)  # 波形データ（可視化用）
    is_original = Column(Boolean, default=True)
    is_public = Column(Boolean, default=False)
    play_count = Column(Integer, default=0)
    like_count = Column(Integer, default=0)
    created_at = Column(DateTime, default=datetime.utcnow)

# app/models/embedding.py
class Embedding(Base):
    __tablename__ = "embeddings"
    
    track_id = Column(UUID(as_uuid=True), ForeignKey("tracks.id"), primary_key=True)
    vector = Column(ARRAY(Float, dimensions=512))  # OpenL3特徴ベクトル
    processed_at = Column(DateTime, default=datetime.utcnow)

# app/models/play_log.py
class PlayLog(Base):
    __tablename__ = "play_logs"
    
    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    user_id = Column(UUID(as_uuid=True), ForeignKey("users.id"))
    track_id = Column(UUID(as_uuid=True), ForeignKey("tracks.id"))
    session_id = Column(String(100))  # セッション識別
    played_duration = Column(Integer)  # 再生時間（秒）
    completed = Column(Boolean, default=False)  # 完全再生
    liked = Column(Boolean, default=False)
    saved = Column(Boolean, default=False)
    skipped = Column(Boolean, default=False)
    recommendation_reason = Column(String(500))  # 推薦理由
    context = Column(JSON)  # 再生コンテキスト（時間、場所等）
    created_at = Column(DateTime, default=datetime.utcnow)
```

---

## API設計

### モバイル専用エンドポイント
```python
# app/routers/mobile.py
from fastapi import APIRouter, Depends, HTTPException
from typing import Optional, List
from ..schemas.mobile import MobileRecommendationRequest, MobileRecommendationResponse

router = APIRouter(prefix="/mobile", tags=["mobile"])

@router.get("/recommendations", response_model=List[MobileRecommendationResponse])
async def get_mobile_recommendations(
    user_id: str,
    limit: int = 20,
    cursor: Optional[str] = None,
    context: Optional[dict] = None,  # 時間帯、位置情報等
    db: Session = Depends(get_db)
):
    """モバイル最適化された推薦API"""
    pass

@router.post("/sync")
async def sync_offline_data(
    user_id: str,
    play_logs: List[dict],
    preferences: dict,
    db: Session = Depends(get_db)
):
    """オフライン時の操作データを同期"""
    pass

@router.get("/offline-package/{user_id}")
async def get_offline_package(
    user_id: str,
    db: Session = Depends(get_db)
):
    """オフライン用データパッケージ配信"""
    pass

@router.post("/push-token")
async def register_push_token(
    user_id: str,
    token: str,
    platform: str,  # ios, android
    db: Session = Depends(get_db)
):
    """プッシュ通知トークン登録"""
    pass
```

### アップロードAPI（モバイル対応）
```python
# app/routers/upload.py
@router.post("/tracks")
async def upload_track_mobile(
    file: UploadFile = File(...),
    title: str = Form(...),
    tags: List[str] = Form([]),
    user_id: str = Form(...),
    chunk_number: Optional[int] = Form(None),  # チャンクアップロード対応
    total_chunks: Optional[int] = Form(None),
    db: Session = Depends(get_db)
):
    """モバイルアプリからの楽曲アップロード（チャンクアップロード対応）"""
    pass
```

---

## モバイルアプリコンポーネント設計

### 音楽プレーヤーサービス
```typescript
// src/services/audio/AudioPlayerService.ts
import TrackPlayer, { Capability, State } from 'react-native-track-player';
import { Audio } from 'expo-av';

export interface Track {
  id: string;
  title: string;
  artist: string;
  url: string;
  artwork?: string;
  duration?: number;
}

export class AudioPlayerService {
  private static instance: AudioPlayerService;
  private currentTrack: Track | null = null;
  private isInitialized = false;

  static getInstance(): AudioPlayerService {
    if (!AudioPlayerService.instance) {
      AudioPlayerService.instance = new AudioPlayerService();
    }
    return AudioPlayerService.instance;
  }

  async initialize(): Promise<void> {
    if (this.isInitialized) return;

    await TrackPlayer.setupPlayer();
    await TrackPlayer.updateOptions({
      capabilities: [
        Capability.Play,
        Capability.Pause,
        Capability.SkipToNext,
        Capability.SkipToPrevious,
        Capability.Stop,
      ],
      compactCapabilities: [
        Capability.Play,
        Capability.Pause,
        Capability.SkipToNext,
      ],
    });

    this.isInitialized = true;
  }

  async playTrack(track: Track): Promise<void> {
    await this.initialize();
    
    await TrackPlayer.reset();
    await TrackPlayer.add({
      id: track.id,
      url: track.url,
      title: track.title,
      artist: track.artist,
      artwork: track.artwork,
      duration: track.duration,
    });
    
    await TrackPlayer.play();
    this.currentTrack = track;
  }

  async playPreview(track: Track, duration: number = 30): Promise<void> {
    await this.playTrack(track);
    
    // 30秒後に自動停止
    setTimeout(async () => {
      await TrackPlayer.pause();
    }, duration * 1000);
  }

  async pause(): Promise<void> {
    await TrackPlayer.pause();
  }

  async resume(): Promise<void> {
    await TrackPlayer.play();
  }

  async stop(): Promise<void> {
    await TrackPlayer.stop();
    this.currentTrack = null;
  }

  getCurrentTrack(): Track | null {
    return this.currentTrack;
  }

  async getState(): Promise<State> {
    return await TrackPlayer.getState();
  }
}
```

### 推薦フィードコンポーネント
```typescript
// src/components/feed/RecommendationFeed.tsx
import React, { useCallback, useRef } from 'react';
import {
  View,
  FlatList,
  Dimensions,
  StyleSheet,
  PanGestureHandler,
  State,
} from 'react-native';
import Animated from 'react-native-reanimated';
import { useQuery } from '@tanstack/react-query';

import { RecommendationCard } from './RecommendationCard';
import { AudioPlayerService } from '../../services/audio/AudioPlayerService';
import { recommendationApi } from '../../services/api/recommendationApi';

const { height: SCREEN_HEIGHT } = Dimensions.get('window');

interface RecommendationFeedProps {
  userId: string;
}

export const RecommendationFeed: React.FC<RecommendationFeedProps> = ({
  userId,
}) => {
  const flatListRef = useRef<FlatList>(null);
  const audioPlayer = AudioPlayerService.getInstance();
  
  const { data: recommendations, isLoading, refetch } = useQuery({
    queryKey: ['recommendations', userId],
    queryFn: () => recommendationApi.getRecommendations(userId),
    staleTime: 5 * 60 * 1000, // 5分間キャッシュ
  });

  const handleSwipeGesture = useCallback(
    (event: any) => {
      const { translationY, velocityY, state } = event.nativeEvent;

      if (state === State.END) {
        if (translationY < -50 || velocityY < -500) {
          // 上スワイプ：次の楽曲
          // flatListRef.current?.scrollToOffset({
          //   offset: currentIndex * SCREEN_HEIGHT + SCREEN_HEIGHT,
          //   animated: true,
          // });
        } else if (translationY > 50 || velocityY > 500) {
          // 下スワイプ：前の楽曲
        }
      }
    },
    []
  );

  const renderRecommendationCard = useCallback(
    ({ item: track, index }: { item: any; index: number }) => (
      <RecommendationCard
        track={track}
        onPlay={() => audioPlayer.playPreview(track)}
        onSave={() => handleSaveTrack(track.id)}
        onSkip={() => handleSkipTrack(track.id)}
        style={{ height: SCREEN_HEIGHT }}
      />
    ),
    []
  );

  const handleSaveTrack = async (trackId: string) => {
    // 保存API呼び出し + ハプティックフィードバック
  };

  const handleSkipTrack = async (trackId: string) => {
    // スキップAPI呼び出し
  };

  if (isLoading) {
    return <LoadingScreen />;
  }

  return (
    <PanGestureHandler onGestureEvent={handleSwipeGesture}>
      <View style={styles.container}>
        <FlatList
          ref={flatListRef}
          data={recommendations}
          renderItem={renderRecommendationCard}
          keyExtractor={(item) => item.id}
          pagingEnabled
          showsVerticalScrollIndicator={false}
          snapToInterval={SCREEN_HEIGHT}
          decelerationRate="fast"
          onEndReached={() => {
            // 追加推薦データ取得
          }}
          onEndReachedThreshold={0.1}
        />
      </View>
    </PanGestureHandler>
  );
};

const styles = StyleSheet.create({
  container: {
    flex: 1,
    backgroundColor: '#000',
  },
});
```

### Redux Store設計
```typescript
// src/store/index.ts
import { configureStore } from '@reduxjs/toolkit';
import { setupListeners } from '@reduxjs/toolkit/query';

import authSlice from './slices/authSlice';
import playerSlice from './slices/playerSlice';
import recommendationSlice from './slices/recommendationSlice';
import offlineSlice from './slices/offlineSlice';
import { apiSlice } from './api/apiSlice';

export const store = configureStore({
  reducer: {
    auth: authSlice,
    player: playerSlice,
    recommendations: recommendationSlice,
    offline: offlineSlice,
    api: apiSlice.reducer,
  },
  middleware: (getDefaultMiddleware) =>
    getDefaultMiddleware({
      serializableCheck: {
        ignoredActions: ['persist/PERSIST'],
      },
    }).concat(apiSlice.middleware),
});

setupListeners(store.dispatch);

export type RootState = ReturnType<typeof store.getState>;
export type AppDispatch = typeof store.dispatch;
```

---

## 開発・デプロイ設定

### package.json (モバイル)
```json
{
  "name": "amatora-mobile",
  "version": "1.0.0",
  "main": "node_modules/expo/AppEntry.js",
  "scripts": {
    "start": "expo start",
    "android": "expo start --android",
    "ios": "expo start --ios",
    "web": "expo start --web",
    "build:android": "eas build --platform android",
    "build:ios": "eas build --platform ios",
    "test": "jest",
    "lint": "eslint . --ext .ts,.tsx",
    "type-check": "tsc --noEmit"
  },
  "dependencies": {
    "expo": "~49.0.0",
    "react": "18.2.0",
    "react-native": "0.72.6",
    "@reduxjs/toolkit": "^1.9.5",
    "react-redux": "^8.1.2",
    "@react-navigation/native": "^6.1.7",
    "@react-navigation/stack": "^6.3.17",
    "@react-navigation/bottom-tabs": "^6.5.8",
    "react-native-track-player": "^4.0.1",
    "expo-av": "~13.4.1",
    "expo-notifications": "~0.20.1",
    "@react-native-async-storage/async-storage": "1.18.2",
    "expo-file-system": "~15.4.3",
    "expo-document-picker": "~11.5.4",
    "@tanstack/react-query": "^4.32.0",
    "axios": "^1.4.0",
    "react-native-gesture-handler": "~2.12.0",
    "react-native-reanimated": "~3.3.0"
  },
  "devDependencies": {
    "@babel/core": "^7.20.0",
    "@types/react": "~18.2.14",
    "@types/react-native": "~0.72.2",
    "typescript": "^5.1.3",
    "jest": "^29.2.1",
    "@testing-library/react-native": "^12.1.3"
  }
}
```

### app.json (Expo設定)
```json
{
  "expo": {
    "name": "Amatora",
    "slug": "amatora-music",
    "version": "1.0.0",
    "orientation": "portrait",
    "icon": "./assets/icon.png",
    "userInterfaceStyle": "dark",
    "splash": {
      "image": "./assets/splash.png",
      "resizeMode": "contain",
      "backgroundColor": "#000000"
    },
    "assetBundlePatterns": ["**/*"],
    "ios": {
      "supportsTablet": true,
      "bundleIdentifier": "com.amatora.music",
      "infoPlist": {
        "UIBackgroundModes": ["audio"]
      }
    },
    "android": {
      "adaptiveIcon": {
        "foregroundImage": "./assets/adaptive-icon.png",
        "backgroundColor": "#000000"
      },
      "package": "com.amatora.music",
      "permissions": [
        "RECORD_AUDIO",
        "READ_EXTERNAL_STORAGE",
        "WRITE_EXTERNAL_STORAGE"
      ]
    },
    "plugins": [
      "expo-notifications",
      [
        "expo-av",
        {
          "microphonePermission": "Allow Amatora to access your microphone for recording audio."
        }
      ]
    ]
  }
}
```

この技術仕様書により、Claude Codeでモバイル版Amatoraプロジェクトを効率的に実装できます。