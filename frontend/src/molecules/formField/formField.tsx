import Input from "../../atoms/input/input";

import "./formField.scss";

interface FormFieldProps {
  label: string;
  value: string;
  onChange: (
    event: React.ChangeEvent<HTMLInputElement>
  ) => void;
  placeholder?: string;
  type?: string;
  disabled?: boolean;
  error?: string;
}

const FormField = ({
  label,
  value,
  onChange,
  placeholder,
  type = "text",
  disabled = false,
  error,
}: FormFieldProps) => {
  return (
    <div className="form-field">
      <label className="form-field__label">
        {label}
      </label>

      <Input
        value={value}
        onChange={onChange}
        placeholder={placeholder}
        type={type}
        disabled={disabled}
      />

      {error && (
        <span className="form-field__error">
          {error}
        </span>
      )}
    </div>
  );
};

export default FormField;