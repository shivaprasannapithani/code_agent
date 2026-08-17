import { useNavigate } from "react-router-dom";

import AuthTemplate from "../../templates/authTemplate/authTemplate";

const LoginPage = () => {
  const navigate = useNavigate();

  const handleSuccess = () => {
    navigate("/");
  };

  return (
    <AuthTemplate
      mode="login"
      onSuccess={handleSuccess}
    />
  );
};

export default LoginPage;