import "./input.scss";

interface InputProps {
  value: string;
  onChange: (
    event: React.ChangeEvent<HTMLInputElement>
  ) => void;
  onKeyDown?: (
    event: React.KeyboardEvent<HTMLInputElement>
  ) => void;
  placeholder?: string;
  disabled?: boolean;
  type?: string;
  className?: string;
}

const Input = ({
  value,
  onChange,
  onKeyDown,
  placeholder,
  disabled = false,
  type = "text",
  className = "",
}: InputProps) => {
  return (
    <input
      type={type}
      className={`input ${className}`}
      value={value}
      onChange={onChange}
      onKeyDown={onKeyDown}
      placeholder={placeholder}
      disabled={disabled}
    />
  );
};

export default Input;