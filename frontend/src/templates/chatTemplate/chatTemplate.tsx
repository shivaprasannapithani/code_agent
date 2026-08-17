import ChatPanel from "../../organisms/chatPanel/chatPanel";

import "./chatTemplate.scss";

const ChatTemplate = () => {
  return (
    <div className="chat-template">

      {/* Sidebar */}
      <aside className="chat-template__sidebar">

        <div className="chat-template__brand">
          <div className="chat-template__logo">
            AI
          </div>

          <div>
            <h2>AI Code Agent</h2>
            <span>Developer Assistant</span>
          </div>
        </div>

        <button className="chat-template__new-chat">
          <span>+</span>
          New Chat
        </button>

        <div className="chat-template__history">

          <p className="chat-template__history-title">
            Recent Chats
          </p>

          <button className="chat-template__history-item">
            <span>💬</span>
            Current Conversation
          </button>

        </div>

        <div className="chat-template__sidebar-footer">
          <span className="chat-template__status-dot" />
          AI Agent Online
        </div>

      </aside>


      {/* Main Content */}
      <main className="chat-template__main">

        {/* Header */}
        <header className="chat-template__header">

          <div>
            <h1>AI Code Assistant</h1>

            <p>
              RAG • GitHub • LangGraph
            </p>
          </div>

          <div className="chat-template__header-status">
            <span className="chat-template__status-dot" />
            Online
          </div>

        </header>


        {/* Chat */}
        <section className="chat-template__content">
          <ChatPanel />
        </section>

      </main>

    </div>
  );
};

export default ChatTemplate;