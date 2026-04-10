import React from 'react';
import { useWebSocket } from './hooks/useWebSocket';
import MapView from './components/MapView';
import AssetList from './components/AssetList';
import { Activity, Radio, Cpu, User } from 'lucide-react';

function App() {
    const { data, status } = useWebSocket('ws://localhost:8000/ws/tracking');

    return (
        <div className="flex flex-col h-screen p-6 gap-6 max-h-screen">
            {/* Header */}
            <header className="flex items-center justify-between glass-card p-4">
                <div className="flex items-center gap-3">
                    <div className="p-2 bg-primary/20 rounded-lg">
                        <Activity className="text-primary w-6 h-6" />
                    </div>
                    <div>
                        <h1 className="text-xl font-bold tracking-tight">CROP-EYE TRACKER</h1>
                        <p className="text-xs text-white/40 uppercase tracking-widest font-semibold">Real-Time Asset Detection</p>
                    </div>
                </div>
                
                <div className="flex items-center gap-6">
                    <div className="flex flex-col items-end">
                        <span className="text-xs text-white/40 uppercase">System Status</span>
                        <div className="flex items-center gap-2">
                            <div className={`w-2 h-2 rounded-full ${status === 'connected' ? 'bg-green-500 animate-pulse' : 'bg-red-500'}`} />
                            <span className="text-sm font-medium capitalize">{status}</span>
                        </div>
                    </div>
                    
                    <div className="h-10 w-[1px] bg-white/10" />
                    
                    <div className="flex flex-col items-end">
                        <span className="text-xs text-white/40 uppercase">Monitored Assets</span>
                        <span className="text-xl font-mono font-bold">{data?.asset_count || 0}</span>
                    </div>
                </div>
            </header>

            {/* Main Content */}
            <main className="flex-1 flex gap-6 overflow-hidden">
                {/* Map View Section */}
                <div className="flex-[2] glass-card overflow-hidden relative border-none shadow-2xl">
                    <MapView trackingData={data} />
                </div>

                {/* Info Panel */}
                <div className="flex-1 flex flex-col gap-6 w-96">
                    <AssetList assets={data?.assets || []} />
                    
                    <div className="glass-card p-4">
                        <h3 className="text-sm font-bold text-white/60 mb-3 flex items-center gap-2 italic uppercase">
                             Calibration Info
                        </h3>
                        <div className="space-y-2 text-xs font-mono text-white/40">
                            <div className="flex justify-between">
                                <span>Ground Area:</span>
                                <span className="text-white">Active</span>
                            </div>
                            <div className="flex justify-between">
                                <span>Transform:</span>
                                <span className="text-white">Homography Matrix</span>
                            </div>
                            <div className="flex justify-between">
                                <span>Smoothing:</span>
                                <span className="text-white">EMA (0.5)</span>
                            </div>
                        </div>
                    </div>
                </div>
            </main>
        </div>
    );
}

export default App;
