import React, { useCallback } from 'react';
import { useDropzone } from 'react-dropzone';
import { motion } from 'framer-motion';

const FileUpload = ({ onFileSelected, disabled }) => {
    const onDrop = useCallback(acceptedFiles => {
        if (acceptedFiles?.length > 0) {
            onFileSelected(acceptedFiles[0]);
        }
    }, [onFileSelected]);

    const { getRootProps, getInputProps, isDragActive } = useDropzone({
        onDrop,
        multiple: false,
        disabled
    });

    return (
        <motion.div
            initial={{ opacity: 0, y: 10 }}
            animate={{ opacity: 1, y: 0 }}
            className={`glass-panel upload-zone ${isDragActive ? 'active' : ''}`}
            {...getRootProps()}
            style={{
                padding: '3rem',
                border: '2px dashed rgba(255,255,255,0.2)',
                textAlign: 'center',
                cursor: disabled ? 'default' : 'pointer',
                transition: 'all 0.3s ease',
                background: isDragActive ? 'rgba(139, 92, 246, 0.1)' : 'rgba(30, 41, 59, 0.7)',
                borderColor: isDragActive ? 'var(--accent-primary)' : 'rgba(255,255,255,0.2)'
            }}
        >
            <input {...getInputProps()} />
            <div style={{ pointerEvents: 'none' }}>
                <p style={{ fontSize: '1.2rem', marginBottom: '1rem', fontWeight: 600 }}>
                    {isDragActive ? "Drop it here!" : "Drag & Drop your file here"}
                </p>
                <p style={{ fontSize: '0.9rem', color: 'var(--text-secondary)' }}>
                    or click to browse
                </p>
            </div>
        </motion.div>
    );
};

export default FileUpload;
