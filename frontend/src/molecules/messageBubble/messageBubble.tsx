import type {
  HTMLAttributes,
  ReactNode,
} from "react";

import ReactMarkdown from "react-markdown";
import remarkGfm from "remark-gfm";

import type { Message } from "../../store/slices/chatSlice";

import "./messageBubble.scss";

interface CodeProps
  extends HTMLAttributes<HTMLElement> {
  children?: ReactNode;
  className?: string;
}

interface MessageBubbleProps {
  message: Message;
}

const CodeBlock = ({
  className,
  children,
  ...props
}: CodeProps) => {
  const match =
    /language-(\w+)/.exec(className || "");

  if (match) {
    return (
      <pre className="code-block">
        <code
          className={className}
          {...props}
        >
          {children}
        </code>
      </pre>
    );
  }

  return (
    <code
      className="inline-code"
      {...props}
    >
      {children}
    </code>
  );
};

const MessageBubble = ({
  message,
}: MessageBubbleProps) => {
  const isUser = message.role === "user";

  return (
    <div
      className={`message-bubble ${
        isUser
          ? "message-bubble--user"
          : "message-bubble--assistant"
      }`}
    >
      <div className="message-bubble__avatar">
        {isUser ? "U" : "AI"}
      </div>

      <div className="message-bubble__content">

        <div className="message-bubble__role">
          {isUser
            ? "You"
            : "AI Code Agent"}
        </div>

        <div className="message-bubble__text">

          {isUser ? (
            <p>{message.content}</p>
          ) : (
            <ReactMarkdown
              remarkPlugins={[remarkGfm]}
              components={{
                code: CodeBlock,
              }}
            >
              {message.content}
            </ReactMarkdown>
          )}

          {message.isStreaming && (
            <span className="message-bubble__cursor">
              ▌
            </span>
          )}

        </div>
      </div>
    </div>
  );
};

export default MessageBubble;