import React from 'react'
import VoteForm from './components/VoteForm';
import VoteStatus from './components/VoteStatus';
import Login from './pages/Login'
import './App.css'

function App() {
  

  return (
    <div>
      <h1>🗳️ Online Voting System</h1>
      <Login />
      <VoteStatus />
      <VoteForm />

    </div>
  );
}

export default App
