import { useState } from "react";

export default function Home() {

  const [message, setMessage] = useState("");
  const [messages, setMessages] = useState([]);
  const [provider, setProvider] = useState("openai");

  const sendMessage = async () => {

    if (!message) return;

    const userMessage = {
      role: "user",
      content: message
    };

    setMessages((prev) => [...prev, userMessage]);

    try {

      const res = await fetch("http://localhost:8000/chat", {
        method: "POST",
        headers: {
          "Content-Type": "application/json"
        },
        body: JSON.stringify({
          session_id: "demo-session",
          message,
          provider
        })
      });

      const data = await res.json();

      console.log(data);

      const botMessage = {
        role: "assistant",
        content: data.response || data.detail || "No response"
      };

      setMessages((prev) => [...prev, botMessage]);

    } catch (error) {

      const botMessage = {
        role: "assistant",
        content: "Error connecting backend"
      };

      setMessages((prev) => [...prev, botMessage]);

      console.error(error);
    }

    setMessage("");
  };

  return (
    <div style={{ padding: 40 }}>

      <h1>LLM Chatbot</h1>

      <select
        value={provider}
        onChange={(e) => setProvider(e.target.value)}
        style={{
          padding: 10,
          marginBottom: 20
        }}
      >
        <option value="openai">OpenAI</option>
        <option value="gemini">Gemini</option>
      </select>

      <div
        style={{
          border: "1px solid gray",
          height: 400,
          overflowY: "scroll",
          padding: 20,
          marginBottom: 20
        }}
      >

        {messages.map((msg, index) => (
          <div key={index}>
            <b>{msg.role}</b>: {msg.content}
          </div>
        ))}

      </div>

      <input
        value={message}
        onChange={(e) => setMessage(e.target.value)}
        placeholder="Type message"
        style={{
          width: "70%",
          padding: 10
        }}
      />

      <button
        onClick={sendMessage}
        style={{
          padding: 10,
          marginLeft: 10
        }}
      >
        Send
      </button>

    </div>
  );
}