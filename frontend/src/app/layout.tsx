import type { Metadata } from 'next'
import './globals.css'

export const metadata: Metadata = {
  title: 'Ori - Company Brain',
  description: 'AI-powered knowledge management for Nigerian businesses',
}

export default function RootLayout({
  children,
}: {
  children: React.ReactNode
}) {
  return (
    <html lang="en">
      <body className="min-h-screen bg-gray-50 dark:bg-gray-900">
        <nav className="bg-white dark:bg-gray-800 shadow-sm">
          <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
            <div className="flex justify-between h-16">
              <div className="flex items-center">
                <span className="text-2xl font-bold text-indigo-600">Ori</span>
                <span className="ml-2 text-gray-500">Company Brain</span>
              </div>
              <div className="flex items-center space-x-4">
                <a href="/" className="text-gray-600 hover:text-gray-900 dark:text-gray-300">
                  Dashboard
                </a>
                <a href="/query" className="text-gray-600 hover:text-gray-900 dark:text-gray-300">
                  Query
                </a>
                <a href="/documents" className="text-gray-600 hover:text-gray-900 dark:text-gray-300">
                  Documents
                </a>
                <a href="/knowledge" className="text-gray-600 hover:text-gray-900 dark:text-gray-300">
                  Knowledge Graph
                </a>
              </div>
            </div>
          </div>
        </nav>
        <main className="max-w-7xl mx-auto py-6 sm:px-6 lg:px-8">
          {children}
        </main>
      </body>
    </html>
  )
}
