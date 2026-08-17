import { useState } from "react";

import Input from "../../atoms/input/input";
import Button from "../../atoms/button/button";

import "./chatInput.scss";

interface ChatInputProps {
  onSend: (message: string) => void;
  disabled?: boolean;
}

const ChatInput = ({
  onSend,
  disabled = false,
}: ChatInputProps) => {
  const [message, setMessage] = useState("");

  const handleSubmit = () => {
    const trimmedMessage = message.trim();

    if (!trimmedMessage || disabled) {
      return;
    }

    onSend(trimmedMessage);
    setMessage("");
  };

  const handleKeyDown = (
    event: React.KeyboardEvent<HTMLInputElement>
  ) => {
    if (event.key === "Enter") {
      event.preventDefault();
      handleSubmit();
    }
  };

  return (
    <div className="chat-input">
      <div className="chat-input__field">
        <Input
          value={message}
          onChange={(event) =>
            setMessage(event.target.value)
          }
          onKeyDown={handleKeyDown}
          placeholder="Ask your AI Code Agent..."
          disabled={disabled}
        />
      </div>

      <Button
        onClick={handleSubmit}
        disabled={
          disabled || !message.trim()
        }
      >
        {disabled ? "..." : "Send"}
      </Button>
    </div>
  );
};

export default ChatInput;