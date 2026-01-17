import React from 'react';
import { motion } from 'framer-motion';

const FormatSelector = ({ formats, selectedFormat, onSelect, disabled }) => {
    if (!formats || formats.length === 0) return null;

    return (
        <motion.div
            initial={{ opacity: 0 }}
            animate={{ opacity: 1 }}
            className="glass-panel"
            style={{
                marginTop: '2rem',
                padding: '2rem',
                textAlign: 'left'
            }}
        >
            <h3 style={{ marginBottom: '1rem', fontSize: '1.1rem' }}>Convert to:</h3>
            <div style={{ display: 'flex', gap: '1rem', flexWrap: 'wrap' }}>
                {formats.map(fmt => (
                    <button
                        key={fmt}
                        onClick={() => onSelect(fmt)}
                        disabled={disabled}
                        style={{
                            padding: '0.6rem 1.2rem',
                            borderRadius: 'var(--radius-sm)',
                            background: selectedFormat === fmt ? 'var(--accent-primary)' : 'rgba(255,255,255,0.1)',
                            color: 'white',
                            border: '1px solid transparent',
                            borderColor: selectedFormat === fmt ? 'transparent' : 'rgba(255,255,255,0.1)',
                            fontWeight: 500,
                            opacity: disabled ? 0.5 : 1
                        }}
                    >
                        {fmt}
                    </button>
                ))}
            </div>
        </motion.div>
    );
};

export default FormatSelector;
