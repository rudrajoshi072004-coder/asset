import React from 'react';
import { User, Package, Zap } from 'lucide-react';

const AssetList = ({ assets }) => {
    return (
        <div className="flex-1 glass-card p-4 overflow-hidden flex flex-col">
            <h3 className="text-sm font-bold text-white/60 mb-4 flex items-center gap-2 italic uppercase">
                <Zap className="w-4 h-4 text-yellow-400 fill-yellow-400" />
                Live Feed
            </h3>
            
            <div className="flex-1 overflow-y-auto pr-2 space-y-2 custom-scrollbar">
                {assets.length === 0 ? (
                    <div className="h-full flex flex-col items-center justify-center opacity-20 text-center">
                        <Package className="w-12 h-12 mb-2" />
                        <p className="text-xs italic uppercase tracking-widest leading-loose">No assets detected <br/> within camera range</p>
                    </div>
                ) : (
                    assets.map((asset) => (
                        <div 
                            key={asset.track_id}
                            className="p-3 bg-white/5 border border-white/5 rounded-lg flex items-center justify-between hover:bg-white/10 transition-colors group"
                        >
                            <div className="flex items-center gap-3">
                                <div className={`p-2 rounded-md ${
                                    asset.class_id === 0 ? 'bg-primary/20 text-primary' : 'bg-orange-500/20 text-orange-500'
                                }`}>
                                    {asset.class_id === 0 ? <User size={16} /> : <Package size={16} />}
                                </div>
                                <div>
                                    <div className="text-xs font-bold uppercase tracking-tight">{asset.class_name}</div>
                                    <div className="text-[10px] text-white/40 font-mono">ID: {asset.track_id}</div>
                                </div>
                            </div>
                            <div className="text-right">
                                <div className="text-[10px] font-mono font-bold text-white/60">
                                    X: {Math.round(asset.map_x)} Y: {Math.round(asset.map_y)}
                                </div>
                                <div className={`text-[8px] font-bold uppercase px-1 border rounded mt-1 inline-block ${
                                    asset.moved ? 'text-green-400 border-green-500/20' : 'text-yellow-400 border-yellow-500/20'
                                }`}>
                                    {asset.moved ? 'Moving' : 'Stationary'}
                                </div>
                            </div>
                        </div>
                    ))
                )}
            </div>
        </div>
    );
};

export default AssetList;
