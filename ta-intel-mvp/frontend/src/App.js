import React, {useEffect, useState} from 'react';

function App(){
  const [jobs, setJobs] = useState([])
  useEffect(()=>{
    fetch('/v1/jobs').then(r=>r.json()).then(d=>setJobs(d.items || []))
  },[])
  return (
    <div style={{fontFamily:'Arial',padding:24}}>
      <h1>TA Intelligence — Demo</h1>
      <p>Recent items (from RSS):</p>
      <ul>
        {jobs.map(j=>(<li key={j.id}><strong>{j.title}</strong> — {j.source}</li>))}
      </ul>
    </div>
  )
}
export default App
