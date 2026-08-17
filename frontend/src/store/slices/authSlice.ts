import { createSlice } from "@reduxjs/toolkit";
import type { PayloadAction } from "@reduxjs/toolkit";

interface AuthState {
  token: string | null;
  email: string | null;
  isAuthenticated: boolean;
}

const initialState: AuthState = {
  token: localStorage.getItem("access_token"),
  email: localStorage.getItem("user_email"),
  isAuthenticated:
    !!localStorage.getItem("access_token"),
};

const authSlice = createSlice({
  name: "auth",
  initialState,

  reducers: {
    login: (
      state,
      action: PayloadAction<{
        token: string;
        email: string;
      }>
    ) => {
      state.token = action.payload.token;
      state.email = action.payload.email;
      state.isAuthenticated = true;

      localStorage.setItem(
        "access_token",
        action.payload.token
      );

      localStorage.setItem(
        "user_email",
        action.payload.email
      );
    },

    logout: (state) => {
      state.token = null;
      state.email = null;
      state.isAuthenticated = false;

      localStorage.removeItem(
        "access_token"
      );

      localStorage.removeItem(
        "user_email"
      );
    },
  },
});

export const {
  login,
  logout,
} = authSlice.actions;

export default authSlice.reducer;