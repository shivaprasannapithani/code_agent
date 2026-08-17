import AuthForm from "../../organisms/authForm/authForm";

import "./authTemplate.scss";

interface AuthTemplateProps {
  mode: "login" | "register";
  onSuccess: () => void;
}

const AuthTemplate = ({
  mode,
  onSuccess,
}: AuthTemplateProps) => {
  return (
    <main className="auth-template">
      <div className="auth-template__background" />

      <div className="auth-template__content">
        <AuthForm
          mode={mode}
          onSuccess={onSuccess}
        />
      </div>
    </main>
  );
};

export default AuthTemplate;