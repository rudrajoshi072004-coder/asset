import React, { useState } from 'react';
import { User, Package, Folder, Car, Truck, Bus } from 'lucide-react';
import Tooltip from './Tooltip';

const Marker = ({ asset }) => {
    const [isHovered, setIsHovered] = useState(false);

    // Strict Color Mapping
    // HUMAN → BLUE, MACHINE → RED, VEHICLE → GREEN, BOTTLE → YELLOW
    const getColorClass = (className) => {
        const name = className.toLowerCase();
        if (name === 'person') return 'bg-blue-500 border-blue-400';
        if (name === 'bottle') return 'bg-yellow-500 border-yellow-400';
        if (['car', 'truck', 'bus', 'vehicle'].includes(name)) return 'bg-green-500 border-green-400';
        if (name === 'machine') return 'bg-red-500 border-red-400';
        return 'bg-gray-500 border-gray-400';
    };

    const getIcon = (className) => {
        const name = className.toLowerCase();
        if (name === 'person') return <User size={14} />;
        if (name === 'bottle') return <Package size={14} />;
        if (['car', 'truck', 'bus'].includes(name)) return <Car size={14} />;
        if (name === 'machine') return <Folder size={14} />;
        return <Package size={14} />;
    };

    return (
        <div
            className="absolute transition-all duration-300 ease-out z-20"
            style={{
                left: `${asset.map_x}px`,
                top: `${asset.map_y}px`,
                transform: 'translate(-50%, -50%)',
            }}
            onMouseEnter={() => setIsHovered(true)}
            onMouseLeave={() => setIsHovered(false)}
        >
            {/* Hover Tooltip */}
            {isHovered && (
                <div className="absolute bottom-full left-1/2 -translate-x-1/2 mb-4">
                    <Tooltip asset={asset} />
                </div>
            )}

            {/* Marker Dot */}
            <div className={`w-6 h-6 rounded-full flex items-center justify-center border-2 shadow-xl marker-pulse text-white ${getColorClass(asset.class_name)}`}>
                {getIcon(asset.class_name)}
            </div>

            {/* Tiny Label under dot */}
            <div className="mt-1.5 text-[8px] font-bold bg-black/90 px-1.5 py-0.5 rounded border border-white/10 uppercase tracking-tighter whitespace-nowrap">
                #{asset.track_id}
            </div>
        </div>
    );
};

export default Marker;
