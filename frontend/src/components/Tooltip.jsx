import React from 'react';

const Tooltip = ({ asset }) => {
    return (
        <div className="tooltip-container glass-card p-3 min-w-[150px] shadow-2xl border-white/20">
            <div className="flex justify-between items-center mb-2">
                <span className="text-[10px] font-bold uppercase text-white/40 tracking-widest">Asset Details</span>
                <span className="text-[10px] font-mono text-primary">#{asset.track_id}</span>
            </div>
            
            <div className="space-y-1.5">
                <div className="flex justify-between text-xs">
                    <span className="text-white/60">Class:</span>
                    <span className="font-bold text-white uppercase">{asset.class_name}</span>
                </div>
                <div className="flex justify-between text-[10px] font-mono">
                    <span className="text-white/40">Map X:</span>
                    <span className="text-white">{Math.round(asset.map_x)}</span>
                </div>
                <div className="flex justify-between text-[10px] font-mono">
                    <span className="text-white/40">Map Y:</span>
                    <span className="text-white">{Math.round(asset.map_y)}</span>
                </div>
                <div className="flex justify-between text-[10px]">
                    <span className="text-white/40">Confidence:</span>
                    <span className="text-green-400">{(asset.confidence * 100).toFixed(1)}%</span>
                </div>
            </div>
        </div>
    );
};

export default Tooltip;
