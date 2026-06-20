import { useMemo, useState } from "react";
import { sendMessage } from "./api";

function createSessionId() {
  return `session-${Date.now()}`;
}

export default function App() {
  const [input, setInput] = useState("");
  const [loading, setLoading] = useState(false);
  const [messages, setMessages] = useState([
    { role: "assistant", content: "Hello! Ask me anything." },
  ]);

  const sessionId = useMemo(() => createSessionId(), []);

  async function onSubmit(event) {
    event.preventDefault();
    const trimmed = input.trim();
    if (!trimmed || loading) {
      return;
    }

    setInput("");
    setLoading(true);
    setMessages((prev) => [...prev, { role: "user", content: trimmed }]);

    try {
      const data = await sendMessage({ sessionId, message: trimmed });
      setMessages((prev) => [...prev, { role: "assistant", content: data.reply }]);
    } catch (error) {
      setMessages((prev) => [
        ...prev,
        {
          role: "assistant",
          content: "I could not reach the backend API. Check that FastAPI is running on port 8000.",
        },
      ]);
    } finally {
      setLoading(false);
    }
  }

  return (
    <main className="page">
      <section className="panel">
        <header className="header">
          <h1>LangGraph Chatbot</h1>
        
        </header>

        <div className="chatWindow">
          {messages.map((message, index) => (
            <article key={`${message.role}-${index}`} className={`bubble ${message.role}`}>
              <strong>{message.role === "user" ? "You" : "Bot"}</strong>
              <p>{message.content}</p>
            </article>
          ))}
        </div>

        <form onSubmit={onSubmit} className="composer">
          <input
            value={input}
            onChange={(event) => setInput(event.target.value)}
            placeholder="Type your message..."
          />
          <button type="submit" disabled={loading}>
            {loading ? "Sending..." : "Send"}
          </button>
        </form>
      </section>
    </main>
  );
}
