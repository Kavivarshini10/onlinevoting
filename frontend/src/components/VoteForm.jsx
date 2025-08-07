import React, { useState } from 'react';

const VoteForm = () => {
  const [candidateId, setCandidateId] = useState('');

  const handleVote = async (e) => {
    e.preventDefault();

    const response = await fetch('http://localhost:8000/api/vote/', {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json',
        Authorization: `Bearer ${localStorage.getItem('accessToken')}`
      },
      body: JSON.stringify({ candidate_id: candidateId })
    });

    const data = await response.json();

    if (response.ok) {
      alert(data.success || 'Vote submitted successfully!');
    } else {
      console.log('Error response:', data);
      alert(data.error || 'Something went wrong.');
    }
  };

  return (
    <form onSubmit={handleVote}>
      <label>Enter Candidate ID to vote:</label>
      <input
        type="number"
        value={candidateId}
        onChange={(e) => setCandidateId(e.target.value)}
        required
      />
      <button type="submit">Submit Vote</button>
    </form>
  );
};

export default VoteForm;

