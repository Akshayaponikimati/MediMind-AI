import { useEffect, useState } from 'react'
import API from './api'
import './App.css'

function App() {
  const [isLogin, setIsLogin] = useState(true)
  const [isAuthenticated, setIsAuthenticated] = useState(
    !!localStorage.getItem('access_token')
  )

  const [name, setName] = useState('')
  const [email, setEmail] = useState('')
  const [password, setPassword] = useState('')
  const [message, setMessage] = useState('')
  const [loading, setLoading] = useState(false)

  const [medicines, setMedicines] = useState([])
  const [medicineName, setMedicineName] = useState('')
  const [dosage, setDosage] = useState('')
  const [frequency, setFrequency] = useState('Once daily')
  const [reminderTime, setReminderTime] = useState('09:00')
  const [medicineMessage, setMedicineMessage] = useState('')
  const [editingId, setEditingId] = useState(null)

  const [history, setHistory] = useState([])
  const [historyMessage, setHistoryMessage] = useState('')

  const [chatMessage, setChatMessage] = useState('')
  const [chatMessages, setChatMessages] = useState([])
  const [chatLoading, setChatLoading] = useState(false)

  const fetchMedicines = async () => {
    try {
      const response = await API.get('/medicines/')
      setMedicines(response.data)
    } catch (error) {
      if (error.response?.status === 401) {
        handleLogout()
      } else {
        setMedicineMessage('Unable to load medicines.')
      }
    }
  }

  const fetchHistory = async () => {
    try {
      const response = await API.get('/history/')
      setHistory(response.data)
      setHistoryMessage('')
    } catch (error) {
      setHistoryMessage(
        error.response?.data?.detail ||
          'Unable to load reminder history.'
      )
    }
  }

  const handleSendMessage = async (e) => {
    e.preventDefault()

    if (!chatMessage.trim()) {
      return
    }

    const userMessage = chatMessage.trim()

    setChatMessages((previous) => [
      ...previous,
      { role: 'user', text: userMessage },
    ])

    setChatMessage('')
    setChatLoading(true)

    try {
      const response = await API.post('/chatbot/', {
        message: userMessage,
      })

      setChatMessages((previous) => [
        ...previous,
        { role: 'ai', text: response.data.reply },
      ])
    } catch (error) {
      setChatMessages((previous) => [
        ...previous,
        {
          role: 'ai',
          text:
            error.response?.data?.detail ||
            'Unable to get a response. Please try again.',
        },
      ])
    } finally {
      setChatLoading(false)
    }
  }

  useEffect(() => {
    if (isAuthenticated) {
      fetchMedicines()
      fetchHistory()
    }
  }, [isAuthenticated])

  const handleSubmit = async (e) => {
    e.preventDefault()
    setMessage('')
    setLoading(true)

    try {
      if (isLogin) {
        const response = await API.post('/users/login', {
          email,
          password,
        })

        localStorage.setItem('access_token', response.data.access_token)
        setIsAuthenticated(true)
      } else {
        await API.post('/users/register', {
          name,
          email,
          password,
        })

        setMessage('Registration successful! Please log in.')
        setIsLogin(true)
        setPassword('')
      }
    } catch (error) {
      setMessage(
        error.response?.data?.detail || 'Something went wrong.'
      )
    } finally {
      setLoading(false)
    }
  }

  const handleLogout = () => {
    localStorage.removeItem('access_token')
    setIsAuthenticated(false)
    setEmail('')
    setPassword('')
    setMedicines([])
    setHistory([])
    setChatMessages([])
    setMessage('')
    setMedicineMessage('')
    setHistoryMessage('')
  }

  const handleAddMedicine = async (e) => {
    e.preventDefault()
    setMedicineMessage('')

    try {
      await API.post('/medicines/', {
        name: medicineName,
        dosage,
        frequency,
        reminder_time: reminderTime,
      })

      setMedicineName('')
      setDosage('')
      setFrequency('Once daily')
      setReminderTime('09:00')
      setMedicineMessage('Medicine added successfully!')

      fetchMedicines()
    } catch (error) {
      setMedicineMessage(
        error.response?.data?.detail || 'Unable to add medicine.'
      )
    }
  }

  const handleEditMedicine = (medicine) => {
    setEditingId(medicine.id)
    setMedicineName(medicine.name)
    setDosage(medicine.dosage)
    setFrequency(medicine.frequency)
    setReminderTime(medicine.reminder_time)
    setMedicineMessage('Editing medicine. Update the details above.')
  }

  const handleUpdateMedicine = async (e) => {
    e.preventDefault()

    try {
      await API.put(`/medicines/${editingId}`, {
        name: medicineName,
        dosage,
        frequency,
        reminder_time: reminderTime,
      })

      setEditingId(null)
      setMedicineName('')
      setDosage('')
      setFrequency('Once daily')
      setReminderTime('09:00')
      setMedicineMessage('Medicine updated successfully!')

      fetchMedicines()
    } catch (error) {
      setMedicineMessage(
        error.response?.data?.detail || 'Unable to update medicine.'
      )
    }
  }

  const handleCancelEdit = () => {
    setEditingId(null)
    setMedicineName('')
    setDosage('')
    setFrequency('Once daily')
    setReminderTime('09:00')
    setMedicineMessage('')
  }

  const handleDeleteMedicine = async (id) => {
    try {
      await API.delete(`/medicines/${id}`)
      setMedicineMessage('Medicine deleted successfully!')
      fetchMedicines()
    } catch (error) {
      setMedicineMessage(
        error.response?.data?.detail || 'Unable to delete medicine.'
      )
    }
  }

  if (isAuthenticated) {
    return (
      <div className="dashboard-page">
        <header className="dashboard-header">
          <h1>💊 MediMind AI</h1>
          <button onClick={handleLogout}>Logout</button>
        </header>

        <main className="dashboard-content">
          <h2>Welcome to MediMind AI!</h2>
          <p>Your personal medicine companion.</p>

          <div className="dashboard-grid">
            <div className="dashboard-card">
              <h3>💊 Medicines</h3>
              <p>Manage your medicines and dosage schedules.</p>
            </div>

            <div className="dashboard-card">
              <h3>🔔 Reminders</h3>
              <p>Stay on track with your medicine reminders.</p>
            </div>

            <div className="dashboard-card">
              <h3>📋 History</h3>
              <p>View your previous medicine reminders.</p>
            </div>

            <div className="dashboard-card">
              <h3>🤖 AI Chatbot</h3>
              <p>Ask questions about your medicines.</p>
            </div>
          </div>

          <section className="medicine-section">
            <h2>Manage Your Medicines</h2>

            <form
              className="medicine-form"
              onSubmit={
                editingId !== null
                  ? handleUpdateMedicine
                  : handleAddMedicine
              }
            >
              <input
                type="text"
                placeholder="Medicine Name"
                value={medicineName}
                onChange={(e) => setMedicineName(e.target.value)}
                required
              />

              <input
                type="text"
                placeholder="Dosage (e.g. 500 mg)"
                value={dosage}
                onChange={(e) => setDosage(e.target.value)}
                required
              />

              <select
                value={frequency}
                onChange={(e) => setFrequency(e.target.value)}
              >
                <option>Once daily</option>
                <option>Twice daily</option>
                <option>Three times daily</option>
              </select>

              <label>Reminder Time</label>

              <input
                type="time"
                value={reminderTime}
                onChange={(e) => setReminderTime(e.target.value)}
                required
              />

              <button type="submit">
                {editingId !== null
                  ? 'Update Medicine'
                  : 'Add Medicine'}
              </button>

              {editingId !== null && (
                <button type="button" onClick={handleCancelEdit}>
                  Cancel Edit
                </button>
              )}
            </form>

            {medicineMessage && (
              <p className="medicine-message">{medicineMessage}</p>
            )}

            <h3>My Medicines</h3>

            {medicines.length === 0 ? (
              <p>No medicines added yet.</p>
            ) : (
              <div className="medicine-list">
                {medicines.map((medicine) => (
                  <div className="medicine-item" key={medicine.id}>
                    <div>
                      <h4>{medicine.name}</h4>
                      <p>Dosage: {medicine.dosage}</p>
                      <p>Frequency: {medicine.frequency}</p>
                      <p>Reminder: {medicine.reminder_time}</p>
                    </div>

                    <div>
                      <button
                        type="button"
                        onClick={() => handleEditMedicine(medicine)}
                      >
                        Edit
                      </button>

                      <button
                        type="button"
                        onClick={() => handleDeleteMedicine(medicine.id)}
                      >
                        Delete
                      </button>
                    </div>
                  </div>
                ))}
              </div>
            )}
          </section>

          <section className="medicine-section">
            <h2>📋 Reminder History</h2>

            {historyMessage && (
              <p className="medicine-message">{historyMessage}</p>
            )}

            <button type="button" onClick={fetchHistory}>
              Refresh History
            </button>

            {history.length === 0 ? (
              <p>No reminder history available yet.</p>
            ) : (
              <div className="medicine-list">
                {history.map((item) => (
                  <div className="medicine-item" key={item.id}>
                    <div>
                      <h4>{item.medicine_name}</h4>
                      <p>Medicine ID: {item.medicine_id}</p>
                      <p>Dosage: {item.dosage}</p>
                      <p>Scheduled Time: {item.reminder_time}</p>
                      <p>
                        Triggered At:{' '}
                        {new Date(item.triggered_at).toLocaleString()}
                      </p>
                      <p>Status: {item.status}</p>
                    </div>
                  </div>
                ))}
              </div>
            )}
          </section>

          <section className="medicine-section">
            <h2>🤖 AI Medicine Chatbot</h2>
            <p>
              Ask general questions about medicines and health.
            </p>

            <div className="chat-messages">
              {chatMessages.length === 0 ? (
                <p>
                  Hello! I'm MediMind AI. How can I help you today?
                </p>
              ) : (
                chatMessages.map((chat, index) => (
                  <div
                    className={`chat-message ${chat.role}`}
                    key={index}
                  >
                    <strong>
                      {chat.role === 'user' ? 'You' : 'MediMind AI'}
                    </strong>
                    <p>{chat.text}</p>
                  </div>
                ))
              )}

              {chatLoading && (
                <p className="chat-loading">
                  MediMind AI is thinking...
                </p>
              )}
            </div>

            <form
              className="chat-form"
              onSubmit={handleSendMessage}
            >
              <input
                type="text"
                placeholder="Ask a medicine-related question..."
                value={chatMessage}
                onChange={(e) => setChatMessage(e.target.value)}
                disabled={chatLoading}
                required
              />

              <button type="submit" disabled={chatLoading}>
                {chatLoading ? 'Sending...' : 'Send'}
              </button>
            </form>

            <p className="chat-disclaimer">
              Important: This chatbot provides general educational
              information only. It does not replace professional
              medical advice. Consult a qualified healthcare
              professional for medical decisions.
            </p>
          </section>
        </main>
      </div>
    )
  }

  return (
    <div className="auth-page">
      <div className="auth-card">
        <div className="auth-logo">💊</div>

        <h1>MediMind AI</h1>

        <p className="auth-subtitle">
          Your personal medicine companion
        </p>

        <div className="auth-tabs">
          <button
            className={isLogin ? 'selected' : 'tab-button'}
            onClick={() => {
              setIsLogin(true)
              setMessage('')
            }}
          >
            Login
          </button>

          <button
            className={!isLogin ? 'selected' : 'tab-button'}
            onClick={() => {
              setIsLogin(false)
              setMessage('')
            }}
          >
            Register
          </button>
        </div>

        <form onSubmit={handleSubmit}>
          {!isLogin && (
            <input
              type="text"
              placeholder="Full Name"
              value={name}
              onChange={(e) => setName(e.target.value)}
              required
            />
          )}

          <input
            type="email"
            placeholder="Email Address"
            value={email}
            onChange={(e) => setEmail(e.target.value)}
            required
          />

          <input
            type="password"
            placeholder="Password"
            value={password}
            onChange={(e) => setPassword(e.target.value)}
            required
          />

          <button type="submit" disabled={loading}>
            {loading
              ? 'Please wait...'
              : isLogin
                ? 'Login'
                : 'Create Account'}
          </button>
        </form>

        {message && <p className="auth-message">{message}</p>}

        <p className="auth-footer">
          Your health, our priority ❤️
        </p>
      </div>
    </div>
  )
}

export default App
