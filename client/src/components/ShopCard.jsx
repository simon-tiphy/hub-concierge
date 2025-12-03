import { motion } from "framer-motion";
import { MapPin, ArrowRight, ExternalLink } from "lucide-react";

export default function ShopCard({ shop }) {
  if (!shop) return null;

  return (
    <motion.div
      initial={{ opacity: 0, y: 20, scale: 0.95 }}
      animate={{ opacity: 1, y: 0, scale: 1 }}
      className="flex-shrink-0 w-72 bg-white rounded-2xl shadow-lg overflow-hidden border border-gray-100 mr-4 snap-center"
    >
      <div className="h-24 bg-gradient-to-r from-emerald-400 to-emerald-600 relative overflow-hidden">
        <div className="absolute inset-0 bg-black/10" />
        <div className="absolute bottom-4 left-4 text-white">
          <p className="text-xs font-bold uppercase tracking-wider opacity-80">
            {shop.category}
          </p>
          <h3 className="text-xl font-bold truncate pr-2">{shop.name}</h3>
        </div>
      </div>

      <div className="p-4 flex flex-col h-[180px]">
        <div className="flex-1">
          <p className="text-gray-600 text-sm leading-relaxed line-clamp-3">
            {shop.description}
          </p>
        </div>

        <div className="mt-4 pt-4 border-t border-gray-50">
          <div className="flex items-center text-gray-500 text-xs font-medium mb-3">
            <MapPin className="w-3 h-3 mr-1 text-emerald-500" />
            {shop.location}
          </div>

          <a
            href={shop.map_url}
            target="_blank"
            rel="noopener noreferrer"
            className="flex items-center justify-center w-full py-2 bg-gray-900 text-white text-sm font-bold rounded-xl hover:bg-gray-800 transition-colors"
          >
            Navigate
            <ExternalLink className="w-4 h-4 ml-2" />
          </a>
        </div>
      </div>
    </motion.div>
  );
}
