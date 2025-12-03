import { motion } from "framer-motion";

const ACTIONS = [
  { label: "☕ Coffee", query: "Where can I get coffee?" },
  { label: "🏧 ATM", query: "Where is the ATM?" },
  { label: "👗 Fashion", query: "I'm looking for clothes" },
  { label: "🚗 Parking", query: "Parking info" },
  { label: "🍔 Food", query: "Where can I eat?" },
  { label: "🎁 Gifts", query: "Gift shops" },
];

export default function QuickActions({ onAction }) {
  return (
    <div className="w-full overflow-x-auto pb-4 pt-2 scrollbar-hide">
      <div className="flex gap-3 px-4">
        {ACTIONS.map((action, index) => (
          <motion.button
            key={action.label}
            initial={{ opacity: 0, y: 20 }}
            animate={{ opacity: 1, y: 0 }}
            transition={{ delay: index * 0.1 }}
            onClick={() => onAction(action.query)}
            className="flex-shrink-0 px-4 py-2 bg-white border-2 border-gray-100 rounded-full text-sm font-semibold text-gray-700 hover:border-emerald-500 hover:text-emerald-600 transition-colors shadow-sm whitespace-nowrap"
          >
            {action.label}
          </motion.button>
        ))}
      </div>
    </div>
  );
}
