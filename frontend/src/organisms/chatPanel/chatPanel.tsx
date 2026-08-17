import { useDispatch, useSelector } from "react-redux";

import type {
  AppDispatch,
  RootState,
} from "../../store/store";

import {
  addMessage,
  updateLastMessage,
  finishStreaming,
  setLoading,
} from "../../store/slices/chatSlice";

import { streamMessage } from "../../services/apiService";

import ChatWindow from "../chatWindow/chatWindow";
import ChatInput from "../../molecules/chatInput/chatInput";

import "./chatPanel.scss";

const ChatPanel = () => {
  const dispatch = useDispatch<AppDispatch>();

  const loading = useSelector(
    (state: RootState) => state.chat.loading
  );

  const handleSend = async (message: string) => {
    dispatch(
      addMessage({
        id: crypto.randomUUID(),
        role: "user",
        content: message,
      })
    );

    dispatch(setLoading(true));

    dispatch(
      addMessage({
        id: crypto.randomUUID(),
        role: "assistant",
        content: "",
        isStreaming: true,
      })
    );

    try {
      await streamMessage(
        message,
        (token: string) => {
          dispatch(
            updateLastMessage(token)
          );
        }
      );

      dispatch(finishStreaming());

    } catch (error) {
      console.error(
        "Streaming error:",
        error
      );

      dispatch(
        updateLastMessage(
          "Sorry, something went wrong."
        )
      );

      dispatch(finishStreaming());

    } finally {
      dispatch(setLoading(false));
    }
  };

  return (
    <div className="chat-panel">
      <ChatWindow />

      <div className="chat-panel__input">
        <ChatInput
          onSend={handleSend}
          disabled={loading}
        />

        <p className="chat-panel__hint">
          AI Code Agent can make mistakes.
          Verify important information.
        </p>
      </div>
    </div>
  );
};

export default ChatPanel;