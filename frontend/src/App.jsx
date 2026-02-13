import { Link, Route, Routes } from 'react-router-dom';
import DashboardPage from './pages/DashboardPage';
import LoginPage from './pages/LoginPage';
import CapsulePage from './pages/CapsulePage';

export default function App() {
  return (
    <div>
      <header className="topbar">
        <h1>Human Capsule</h1>
        <nav>
          <Link to="/">Dashboard</Link>
          <Link to="/login">Login</Link>
        </nav>
      </header>
      <Routes>
        <Route path="/" element={<DashboardPage />} />
        <Route path="/login" element={<LoginPage />} />
        <Route path="/capsule/:id" element={<CapsulePage />} />
      </Routes>
    </div>
  );
}
