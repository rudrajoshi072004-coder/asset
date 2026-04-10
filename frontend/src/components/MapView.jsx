import React from 'react';
import Marker from './Marker';

const MapView = ({ trackingData }) => {
    const assets = trackingData?.assets || [];
    const mapWidth = trackingData?.map?.width || trackingData?.map_width || 800;
    const mapHeight = trackingData?.map?.height || trackingData?.map_height || 600;

    return (
        <div className="w-full h-full relative map-gradient flex items-center justify-center p-8 overflow-hidden select-none">
            {/* The Map Surface */}
            <div 
                className="relative bg-[#0d0d10] border-2 border-white/5 shadow-[0_0_50px_rgba(0,0,0,0.5)] rounded-sm overflow-hidden" 
                style={{ width: `${mapWidth}px`, height: `${mapHeight}px` }}
            >
                {/* Fixed Grid Background */}
                <div className="absolute inset-0 opacity-[0.03] pointer-events-none" 
                     style={{ 
                        backgroundImage: 'linear-gradient(#fff 1px, transparent 1px), linear-gradient(90deg, #fff 1px, transparent 1px)', 
                        backgroundSize: '25px 25px' 
                     }} />

                {/* Perspective visualization lines (simulating corners) */}
                <div className="absolute inset-0 border-[20px] border-white/5 opacity-10 pointer-events-none rounded-sm" />

                {/* Render Each Tracked Asset */}
                {assets.map((asset) => (
                    <Marker key={asset.track_id} asset={asset} />
                ))}

                {/* System Reference Info */}
                <div className="absolute bottom-3 left-3 flex flex-col gap-1 opacity-20 font-mono text-[7px] tracking-widest uppercase">
                    <span>Fixed Frame View</span>
                    <span>Homography Active</span>
                    <span>Ref: (0,0) → ({mapWidth},{mapHeight})</span>
                </div>
            </div>
            
            {/* Loading Overlay */}
            {!trackingData && (
                <div className="absolute inset-0 flex items-center justify-center bg-black/60 backdrop-blur-md z-50">
                    <div className="text-center">
                        <div className="w-12 h-12 border-4 border-primary border-t-transparent rounded-full animate-spin mx-auto mb-6" />
                        <h2 className="text-lg font-bold tracking-widest text-white/50 italic uppercase">Initialising Data Stream</h2>
                        <p className="text-xs text-white/30 mt-2 uppercase tracking-tight">Backend: Offline or Waiting for Camera</p>
                    </div>
                </div>
            )}
        </div>
    );
};

export default MapView;
