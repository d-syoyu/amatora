import React, { useEffect } from 'react';
import { Provider } from 'react-redux';
import { StatusBar } from 'expo-status-bar';

import { store } from './src/store';
import { AppNavigator } from './src/navigation/AppNavigator';
import { loadStoredAuth } from './src/store/slices/authSlice';

export default function App() {
  useEffect(() => {
    // Load stored authentication on app start
    store.dispatch(loadStoredAuth());
  }, []);

  return (
    <Provider store={store}>
      <AppNavigator />
      <StatusBar style="light" />
    </Provider>
  );
}