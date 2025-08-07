import React, { useEffect, useState } from 'react';
import axios from 'axios';

function VoteStatus() {
  const [hasVoted, setHasVoted] = useState(null);

  useEffect(() => {
    axios.get('/api/vote/status/', {
      headers: {
        Authorization: `Bearer ${localStorage.getItem('token')}`  // If using token auth
      }
    })
    .then(res => setHasVoted(res.data.has_voted))
    .catch(err => console.log(err));
  }, []);

  return (
    <div>
      {hasVoted === null ? (
        <p>Checking vote status...</p>
      ) : hasVoted ? (
        <p>✅ You have already voted.</p>
      ) : (
        <p>🗳️ You can vote now.</p>
      )}
    </div>
  );
}

export default VoteStatus;
