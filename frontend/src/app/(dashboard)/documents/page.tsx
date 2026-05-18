'use client'

import { useState } from 'react'

export default function DocumentsPage() {
  const [uploading, setUploading] = useState(false)
  const [message, setMessage] = useState('')

  const handleUpload = async (e: React.ChangeEvent<HTMLInputElement>) => {
    const file = e.target.files?.[0]
    if (!file) return

    setUploading(true)
    setMessage('')

    const formData = new FormData()
    formData.append('file', file)
    formData.append('tenant_id', 'pilot_001')

    try {
      const response = await fetch('http://localhost:8000/api/v1/ingest/upload', {
        method: 'POST',
        headers: {
          'X-API-Key': process.env.NEXT_PUBLIC_API_KEY || 'change_me_in_production',
        },
        body: formData,
      })

      if (!response.ok) {
        throw new Error('Upload failed')
      }

      const data = await response.json()
      setMessage(`Document queued for ingestion. Job ID: ${data.job_id}`)
    } catch (err) {
      setMessage('Failed to upload document. Please try again.')
    } finally {
      setUploading(false)
    }
  }

  return (
    <div className="px-4 py-6 sm:px-0">
      <div className="mb-8">
        <h1 className="text-3xl font-bold text-gray-900 dark:text-white">
          Documents
        </h1>
        <p className="mt-2 text-gray-600 dark:text-gray-400">
          Upload documents to build your company's knowledge base.
        </p>
      </div>

      <div className="bg-white dark:bg-gray-800 shadow rounded-lg p-6">
        <h2 className="text-lg font-medium text-gray-900 dark:text-white mb-4">Upload Document</h2>
        
        <div className="border-2 border-dashed border-gray-300 dark:border-gray-600 rounded-lg p-8 text-center">
          <input
            type="file"
            accept=".pdf,.docx,.pptx,.xlsx,.txt"
            onChange={handleUpload}
            disabled={uploading}
            className="hidden"
            id="file-upload"
          />
          <label
            htmlFor="file-upload"
            className="cursor-pointer inline-flex items-center px-4 py-2 border border-transparent text-sm font-medium rounded-md shadow-sm text-white bg-indigo-600 hover:bg-indigo-700 disabled:opacity-50"
          >
            {uploading ? 'Uploading...' : 'Select File'}
          </label>
          <p className="mt-2 text-sm text-gray-500 dark:text-gray-400">
            Supported formats: PDF, DOCX, PPTX, XLSX, TXT (max 50MB)
          </p>
        </div>

        {message && (
          <div className="mt-4 p-4 bg-blue-50 dark:bg-blue-900/20 border border-blue-200 dark:border-blue-800 rounded-lg">
            <p className="text-blue-600 dark:text-blue-400">{message}</p>
          </div>
        )}
      </div>

      <div className="mt-8 bg-white dark:bg-gray-800 shadow rounded-lg p-6">
        <h2 className="text-lg font-medium text-gray-900 dark:text-white mb-4">Recent Documents</h2>
        <p className="text-gray-500 dark:text-gray-400">
          Document history will be displayed here in Phase 2.
        </p>
      </div>
    </div>
  )
}
