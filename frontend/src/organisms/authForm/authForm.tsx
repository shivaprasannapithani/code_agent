import { useState } from "react";
import { useDispatch } from "react-redux";

import type { AppDispatch } from "../../store/store";

import { login } from "../../store/slices/authSlice";

import FormField from "../../molecules/formField/formField";
import Button from "../../atoms/button/button";

import "./authForm.scss";

const API_BASE_URL = "http://127.0.0.1:8000";

interface AuthFormProps {
  mode: "login" | "register";
  onSuccess?: () => void;
}

const AuthForm = ({
  mode,
  onSuccess,
}: AuthFormProps) => {
  const dispatch = useDispatch<AppDispatch>();

  const [email, setEmail] = useState("");
  const [password, setPassword] =
    useState("");

  const [error, setError] =
    useState("");

  const [loading, setLoading] =
    useState(false);

  const isLogin = mode === "login";

  const handleSubmit = async (
    event: React.FormEvent
  ) => {
    event.preventDefault();

    setError("");

    if (!email.trim() || !password.trim()) {
      setError(
        "Email and password are required."
      );

      return;
    }

    setLoading(true);

    try {
      const endpoint = isLogin
        ? "/auth/login"
        : "/auth/register";

      const response = await fetch(
        `${API_BASE_URL}${endpoint}`,
        {
          method: "POST",

          headers: {
            "Content-Type":
              "application/json",
          },

          body: JSON.stringify({
            email: email.trim(),
            password,
          }),
        }
      );

      const data = await response.json();

      if (!response.ok) {
        throw new Error(
          data.detail ||
            "Authentication failed."
        );
      }

      if (isLogin) {
        dispatch(
          login({
            token: data.access_token,
            email: email.trim(),
          })
        );

        onSuccess?.();

        return;
      }

      // Registration successful.
      // Automatically log in after registration.
      const loginResponse = await fetch(
        `${API_BASE_URL}/auth/login`,
        {
          method: "POST",

          headers: {
            "Content-Type":
              "application/json",
          },

          body: JSON.stringify({
            email: email.trim(),
            password,
          }),
        }
      );

      const loginData =
        await loginResponse.json();

      if (!loginResponse.ok) {
        throw new Error(
          loginData.detail ||
            "Registration successful, but login failed."
        );
      }

      dispatch(
        login({
          token: loginData.access_token,
          email: email.trim(),
        })
      );

      onSuccess?.();

    } catch (error) {
      setError(
        error instanceof Error
          ? error.message
          : "Something went wrong."
      );
    } finally {
      setLoading(false);
    }
  };

  return (
    <form
      className="auth-form"
      onSubmit={handleSubmit}
    >
      <div className="auth-form__header">
        <div className="auth-form__logo">
          AI
        </div>

        <h1>
          {isLogin
            ? "Welcome back"
            : "Create your account"}
        </h1>

        <p>
          {isLogin
            ? "Sign in to continue to AI Code Agent."
            : "Create an account to start using AI Code Agent."}
        </p>
      </div>

      <div className="auth-form__fields">
        <FormField
          label="Email"
          value={email}
          onChange={(event) =>
            setEmail(event.target.value)
          }
          placeholder="you@example.com"
          type="email"
          disabled={loading}
        />

        <FormField
          label="Password"
          value={password}
          onChange={(event) =>
            setPassword(event.target.value)
          }
          placeholder="Enter your password"
          type="password"
          disabled={loading}
        />
      </div>

      {error && (
        <div className="auth-form__error">
          {error}
        </div>
      )}

      <Button
        type="submit"
        disabled={loading}
      >
        {loading
          ? "Please wait..."
          : isLogin
            ? "Sign In"
            : "Create Account"}
      </Button>
    </form>
  );
};

export default AuthForm;