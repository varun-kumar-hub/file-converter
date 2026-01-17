import React from 'react';

const Layout = ({ children }) => {
    return (
        <div className="layout-container">
            <header style={{ padding: '2rem 0', marginBottom: '2rem' }}>
                <h1 style={{
                    fontSize: '3.5rem',
                    background: 'linear-gradient(to right, #8b5cf6, #ec4899)',
                    WebkitBackgroundClip: 'text',
                    WebkitTextFillColor: 'transparent',
                    marginBottom: '0.5rem'
                }}>
                    File Converter
                </h1>
                <p style={{ color: 'var(--text-secondary)', fontSize: '1.2rem' }}>
                    Secure, Local, Unlimited.
                </p>
            </header>

            <main style={{ width: '100%', maxWidth: '800px', margin: '0 auto' }}>
                {children}
            </main>

            <footer style={{ marginTop: '4rem', color: 'rgba(255,255,255,0.3)', fontSize: '0.9rem' }}>
                <p>Run locally on your machine. No upload to cloud.</p>
                <p style={{ marginTop: '0.5rem' }}>v1.0 • Open Source</p>
            </footer>
        </div>
    );
};

export default Layout;
