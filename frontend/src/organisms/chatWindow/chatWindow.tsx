import { useSelector } from "react-redux";

import type { RootState } from "../../store/store";

import MessageBubble from "../../molecules/messageBubble/messageBubble";

import "./chatWindow.scss";

const ChatWindow = () => {
  const messages = useSelector(
    (state: RootState) => state.chat.messages
  );

  return (
    <div className="chat-window">
      {messages.length === 0 ? (
        <div className="chat-window__empty">
          <div className="chat-window__icon">
            AI
          </div>

          <h2>AI Code Agent</h2>

          <p>
            Ask questions about your code,
            documentation, or GitHub repository.
          </p>
        </div>
      ) : (
        <div className="chat-window__messages">
          {messages.map((message) => (
            <MessageBubble
              key={message.id}
              message={message}
            />
          ))}
        </div>
      )}
    </div>
  );
};

export default ChatWindow;