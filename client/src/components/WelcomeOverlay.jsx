import { motion } from "framer-motion";
import { Sparkles } from "lucide-react";

export default function WelcomeOverlay({ onStart }) {
  return (
    <motion.div
      initial={{ opacity: 0 }}
      animate={{ opacity: 1 }}
      exit={{ opacity: 0 }}
      className="fixed inset-0 z-50 flex flex-col items-center justify-center bg-white/90 backdrop-blur-xl"
    >
      <motion.div
        initial={{ scale: 0.8, opacity: 0 }}
        animate={{ scale: 1, opacity: 1 }}
        transition={{ delay: 0.2, duration: 0.5 }}
        className="text-center"
      >
        <div className="mb-6 flex justify-center">
          <div className="p-4 bg-emerald-500 rounded-2xl shadow-neo rotate-3">
            <Sparkles className="w-12 h-12 text-white" />
          </div>
        </div>

        <h1 className="text-4xl font-extrabold text-gray-900 mb-2 tracking-tight">
          The Hub
        </h1>
        <p className="text-gray-500 text-lg mb-8 font-medium">
          Digital Concierge
        </p>

        <motion.button
          whileHover={{ scale: 1.05 }}
          whileTap={{ scale: 0.95 }}
          onClick={onStart}
          className="px-8 py-4 bg-gray-900 text-white font-bold rounded-xl shadow-neo hover:shadow-neo-sm transition-all"
        >
          Tap to Start
        </motion.button>
      </motion.div>
    </motion.div>
  );
}
