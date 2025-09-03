# Amatora - Indie Music Discovery Platform

Amatora is a mobile music discovery platform focused on indie and amateur musicians. Built with React Native (Expo) for the frontend and FastAPI for the backend.

## 🎵 Features

- **Music Discovery**: Personalized recommendations for indie music
- **Audio Player**: Full-featured music player with queue management  
- **User Profiles**: Artist and listener profiles with preferences
- **Upload System**: Musicians can upload and share their tracks
- **Offline Support**: Download tracks for offline listening
- **Cross-Platform**: iOS and Android support via React Native

## 🏗️ Tech Stack

### Frontend (Mobile App)
- **Framework**: React Native + Expo SDK 51
- **Language**: TypeScript  
- **State Management**: Redux Toolkit + RTK Query
- **Navigation**: React Navigation v6
- **Audio**: Expo AV + React Native Track Player
- **UI Components**: React Native Elements

### Backend (API)
- **Framework**: FastAPI
- **Database**: SQLite (development) / PostgreSQL (production)
- **Authentication**: JWT with bcrypt
- **Caching**: Redis
- **Audio Processing**: OpenL3, librosa, faiss
- **Background Tasks**: Celery

## 🚀 Getting Started

### Prerequisites
- Node.js 18+
- Python 3.9+
- Docker (optional)
- Expo Go app (for mobile testing)

### Backend Setup
```bash
cd backend
pip install -r requirements.txt
python -m uvicorn app.main:app --reload
```

### Mobile App Setup  
```bash
cd amatora-mobile
npm install --legacy-peer-deps
npx expo start
```

### Docker Setup (Optional)
```bash
docker-compose -f docker-compose.mobile.yml up -d
```

## 📱 Mobile Testing

1. Install Expo Go on your mobile device
2. Start the development server: `npx expo start`
3. Scan the QR code with Expo Go
4. Or enter manually: `exp://[YOUR_IP]:8081`

## 🗂️ Project Structure

```
amatora/
├── amatora-mobile/          # React Native mobile app
│   ├── src/
│   │   ├── components/      # Reusable UI components
│   │   ├── screens/         # App screens
│   │   ├── navigation/      # Navigation setup
│   │   ├── store/           # Redux store & slices
│   │   ├── services/        # API services
│   │   └── types/           # TypeScript types
│   └── package.json
├── backend/                 # FastAPI backend
│   ├── app/
│   │   ├── models/          # Database models  
│   │   ├── routers/         # API endpoints
│   │   ├── services/        # Business logic
│   │   └── main.py          # FastAPI app
│   └── requirements.txt
├── docker-compose.mobile.yml
└── README.md
```

## 🎯 API Endpoints

- `GET /` - Health check
- `POST /auth/register` - User registration
- `POST /auth/login` - User login  
- `GET /mobile/recommendations` - Get music recommendations
- `POST /mobile/sync` - Sync offline data
- `POST /upload/tracks` - Upload music tracks

## 🛠️ Development

### Running Tests
```bash
# Mobile app
cd amatora-mobile  
npm test

# Backend
cd backend
pytest
```

### Code Quality
```bash
# Mobile app linting
cd amatora-mobile
npm run lint

# Backend formatting  
cd backend
black . && isort .
```

## 📄 License

This project is licensed under the MIT License.

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests if applicable
5. Submit a pull request

---

Built with ❤️ for indie music discovery