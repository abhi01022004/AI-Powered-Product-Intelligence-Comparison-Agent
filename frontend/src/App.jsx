import React, { useState } from 'react'

const API_BASE = 'http://localhost:8000'

export default function App() {
  const [query, setQuery] = useState('')
  const [results, setResults] = useState([])

  async function doSearch() {
    const res = await fetch(`${API_BASE}/search?q=${encodeURIComponent(query)}`)
    const data = await res.json()
    setResults(data)
  }

  return (
    <div style={{ fontFamily: 'ui-sans-serif', padding: 24 }}>
      <h1>Product Intelligence</h1>
      <div style={{ display: 'flex', gap: 8 }}>
        <input value={query} onChange={e => setQuery(e.target.value)} placeholder="Search product title..." />
        <button onClick={doSearch}>Search</button>
      </div>
      <ul>
        {results.map(r => (
          <li key={r.id}>
            #{r.id} {r.title || '(no title)'} — {r.price_cents!=null ? `$${(r.price_cents/100).toFixed(2)}` : 'N/A'} {r.currency || ''}
          </li>
        ))}
      </ul>
    </div>
  )
}
