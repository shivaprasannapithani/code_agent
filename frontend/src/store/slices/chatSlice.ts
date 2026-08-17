import { createSlice } from "@reduxjs/toolkit";
import type { PayloadAction } from "@reduxjs/toolkit";

export interface Message {
  id: string;
  role: "user" | "assistant";
  content: string;
  isStreaming?: boolean;
}

interface ChatState {
  messages: Message[];
  loading: boolean;
}

const initialState: ChatState = {
  messages: [],
  loading: false,
};

const chatSlice = createSlice({
  name: "chat",
  initialState,

  reducers: {
    addMessage: (
      state,
      action: PayloadAction<Message>
    ) => {
      state.messages.push(action.payload);
    },

    updateLastMessage: (
      state,
      action: PayloadAction<string>
    ) => {
      const lastMessage =
        state.messages[state.messages.length - 1];

      if (lastMessage) {
        lastMessage.content += action.payload;
      }
    },

    finishStreaming: (state) => {
      const lastMessage =
        state.messages[state.messages.length - 1];

      if (lastMessage) {
        lastMessage.isStreaming = false;
      }
    },

    setLoading: (
      state,
      action: PayloadAction<boolean>
    ) => {
      state.loading = action.payload;
    },

    clearMessages: (state) => {
      state.messages = [];
    },
  },
});

export const {
  addMessage,
  updateLastMessage,
  finishStreaming,
  setLoading,
  clearMessages,
} = chatSlice.actions;

export default chatSlice.reducer;