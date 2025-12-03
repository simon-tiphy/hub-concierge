import { useState } from "react";
import { AnimatePresence } from "framer-motion";
import WelcomeOverlay from "./components/WelcomeOverlay";
import ChatInterface from "./components/ChatInterface";

function App() {
  const [hasStarted, setHasStarted] = useState(false);

  return (
    <div className="h-screen w-full bg-gray-50 overflow-hidden font-sans text-gray-900">
      <AnimatePresence>
        {!hasStarted && <WelcomeOverlay onStart={() => setHasStarted(true)} />}
      </AnimatePresence>

      {hasStarted && <ChatInterface />}
    </div>
  );
}

export default App;
