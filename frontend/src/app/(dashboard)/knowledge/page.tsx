'use client'

export default function KnowledgePage() {
  return (
    <div className="px-4 py-6 sm:px-0">
      <div className="mb-8">
        <h1 className="text-3xl font-bold text-gray-900 dark:text-white">
          Knowledge Graph
        </h1>
        <p className="mt-2 text-gray-600 dark:text-gray-400">
          Visualize your company's knowledge connections.
        </p>
      </div>

      <div className="bg-white dark:bg-gray-800 shadow rounded-lg p-6" style={{ height: '600px' }}>
        <div className="flex items-center justify-center h-full text-gray-500 dark:text-gray-400">
          <div className="text-center">
            <svg className="mx-auto h-12 w-12 text-gray-400" fill="none" viewBox="0 0 24 24" stroke="currentColor">
              <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M13 10V3L4 14h7v7l9-11h-7z" />
            </svg>
            <h3 className="mt-2 text-sm font-medium text-gray-900 dark:text-white">Knowledge Graph Viewer</h3>
            <p className="mt-1 text-sm text-gray-500">
              Interactive graph visualization coming in Phase 2.
            </p>
            <p className="mt-4 text-xs text-gray-400">
              Will use Sigma.js + Graphology for visualization.
            </p>
          </div>
        </div>
      </div>
    </div>
  )
}
