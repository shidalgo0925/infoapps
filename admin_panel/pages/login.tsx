import React, { useState } from 'react';

export default function Login() {
  const [email, setEmail] = useState('');
  const [password, setPassword] = useState('');

  return (
    <main style={{ padding: 24 }}>
      <h1>Login Admin</h1>
      <div style={{ display: 'flex', flexDirection: 'column', gap: 8, width: 320 }}>
        <input placeholder="Email" value={email} onChange={(e) => setEmail(e.target.value)} />
        <input placeholder="Clave" type="password" value={password} onChange={(e) => setPassword(e.target.value)} />
        <button>Entrar</button>
      </div>
    </main>
  );
}
