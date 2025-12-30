// src/firebase.js
import { initializeApp } from "firebase/app";
import { getAuth, GoogleAuthProvider, signInWithPopup } from "firebase/auth";

const firebaseConfig = {
   apiKey: "AIzaSyDM7A9wAvZvF5TDcsmVAK-RZblY7uZIM8w",
  authDomain: "medrepsumm.firebaseapp.com",
  projectId: "medrepsumm",
  storageBucket: "medrepsumm.firebasestorage.app",
  messagingSenderId: "864542399726",
  appId: "1:864542399726:web:f9eb8289fd150c7c97a7ff"
};

const app = initializeApp(firebaseConfig);
export const auth = getAuth(app);
export const googleProvider = new GoogleAuthProvider();

export const googleLogin = async () => {
  try {
    const result = await signInWithPopup(auth, googleProvider);
    return {
      email: result.user.email,
      full_name: result.user.displayName,
      google_uid: result.user.uid
    };
  } catch (err) {
    console.error(err);
    return null;
  }
};
