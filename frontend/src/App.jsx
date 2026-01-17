import React, { useState } from 'react';
import axios from 'axios';
import Layout from './components/Layout';
import FileUpload from './components/FileUpload';
import FormatSelector from './components/FormatSelector';
import ConversionStatus from './components/ConversionStatus';

// Base URL for API
const API_URL = 'http://127.0.0.1:8000';

function App() {
  const [file, setFile] = useState(null);
  const [fileData, setFileData] = useState(null); // { file_id, detected_type, valid_outputs }
  const [targetFormat, setTargetFormat] = useState(null);
  const [status, setStatus] = useState('idle'); // idle, uploading, processing, done, error
  const [downloadUrl, setDownloadUrl] = useState(null);

  const handleFileSelect = async (selectedFile) => {
    setFile(selectedFile);
    setStatus('uploading');
    setTargetFormat(null);
    setDownloadUrl(null);

    const formData = new FormData();
    formData.append('file', selectedFile);

    try {
      const response = await axios.post(`${API_URL}/upload`, formData);
      setFileData(response.data);
      setStatus('idle');
    } catch (error) {
      console.error("Upload failed", error);
      setStatus('error');
    }
  };

  const handleConvert = async () => {
    if (!fileData || !targetFormat) return;

    setStatus('processing');

    try {
      const response = await axios.post(`${API_URL}/convert`, {
        file_id: fileData.file_id,
        target_format: targetFormat
      });

      // response.data.download_url might be relative e.g. /download/filename
      const url = `${API_URL}${response.data.download_url}`;
      setDownloadUrl(url);
      setStatus('done');
    } catch (error) {
      console.error("Conversion failed", error);
      setStatus('error');
      alert(`Error: ${error.response?.data?.detail || error.message}`);
    }
  };

  return (
    <Layout>
      <FileUpload onFileSelected={handleFileSelect} disabled={status === 'processing' || status === 'uploading'} />

      {fileData && status !== 'error' && (
        <div className="fade-in">
          <div style={{ marginTop: '1rem', textAlign: 'left', color: 'var(--text-secondary)' }}>
            Detected: <span style={{ color: 'white' }}>{fileData.detected_type}</span>
          </div>

          <FormatSelector
            formats={fileData.valid_outputs}
            selectedFormat={targetFormat}
            onSelect={setTargetFormat}
            disabled={status === 'processing'}
          />

          {targetFormat && status !== 'processing' && status !== 'done' && (
            <div style={{ marginTop: '2rem', textAlign: 'center' }}>
              <button
                onClick={handleConvert}
                className="btn-primary"
                style={{ width: '100%' }}
              >
                Convert to {targetFormat}
              </button>
            </div>
          )}
        </div>
      )}

      <ConversionStatus status={status} downloadUrl={downloadUrl} />

    </Layout>
  );
}

export default App;
