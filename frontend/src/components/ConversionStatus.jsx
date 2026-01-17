import React from 'react';
import { motion } from 'framer-motion';

const ConversionStatus = ({ status, progress, downloadUrl }) => {
    // status: 'idle' | 'uploading' | 'processing' | 'done' | 'error'

    if (status === 'idle') return null;

    return (
        <motion.div
            initial={{ opacity: 0, y: 10 }}
            animate={{ opacity: 1, y: 0 }}
            className="glass-panel"
            style={{
                marginTop: '2rem',
                padding: '2rem',
                textAlign: 'center'
            }}
        >
            {status === 'uploading' && (
                <div>
                    <h3 style={{ marginBottom: '1rem' }}>Uploading...</h3>
                    <div className="progress-bar-container" style={{ background: 'rgba(255,255,255,0.1)', borderRadius: '10px', height: '10px', overflow: 'hidden' }}>
                        <div style={{ width: '50%', background: 'var(--accent-primary)', height: '100%', borderRadius: '10px' }} className="animate-pulse"></div>
                    </div>
                </div>
            )}

            {status === 'processing' && (
                <div>
                    <h3 style={{ marginBottom: '1rem' }}>Converting...</h3>
                    <div className="spinner" style={{ margin: '0 auto', width: '40px', height: '40px', border: '4px solid rgba(255,255,255,0.1)', borderTopColor: 'var(--accent-secondary)', borderRadius: '50%', animation: 'spin 1s linear infinite' }}></div>
                    <style>{`@keyframes spin { 0% { transform: rotate(0deg); } 100% { transform: rotate(360deg); } }`}</style>
                </div>
            )}

            {status === 'done' && (
                <motion.div initial={{ scale: 0.9 }} animate={{ scale: 1 }}>
                    <div style={{ color: 'var(--success)', fontSize: '3rem', marginBottom: '1rem' }}>✓</div>
                    <h3 style={{ marginBottom: '1.5rem' }}>Conversion Complete!</h3>
                    <a
                        href={downloadUrl}
                        className="btn-primary"
                        style={{ textDecoration: 'none', display: 'inline-block' }}
                        download
                    >
                        Download File
                    </a>
                </motion.div>
            )}

            {status === 'error' && (
                <div>
                    <div style={{ color: 'var(--error)', fontSize: '3rem', marginBottom: '1rem' }}>⚠</div>
                    <h3 style={{ color: 'var(--error)' }}>Something went wrong</h3>
                    <p style={{ color: 'var(--text-secondary)' }}>Please try again.</p>
                </div>
            )}
        </motion.div>
    );
};

export default ConversionStatus;
