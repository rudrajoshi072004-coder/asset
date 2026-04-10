import { useState, useEffect, useRef, useCallback } from 'react';

export const useWebSocket = (url) => {
    const [data, setData] = useState(null);
    const [status, setStatus] = useState('connecting');
    const ws = useRef(null);

    const connect = useCallback(() => {
        setStatus('connecting');
        ws.current = new WebSocket(url);

        ws.current.onopen = () => {
            console.log('WebSocket connected');
            setStatus('connected');
        };

        ws.current.onmessage = (event) => {
            try {
                const payload = JSON.parse(event.data);
                setData(payload);
            } catch (err) {
                console.error('Failed to parse WS message:', err);
            }
        };

        ws.current.onerror = (err) => {
            console.error('WebSocket error:', err);
            setStatus('error');
        };

        ws.current.onclose = () => {
            console.log('WebSocket disconnected');
            setStatus('disconnected');
            // Reconnect after 3 seconds
            setTimeout(connect, 3000);
        };
    }, [url]);

    useEffect(() => {
        connect();
        return () => {
            if (ws.current) {
                ws.current.close();
            }
        };
    }, [connect]);

    return { data, status };
};
