import React, { useState, useEffect } from "react";
import UploadPage from "./components/UploadPage";
import QueryView from "./components/QueryView";
import Dashboard from "./components/Dashboard";
import LoginPage from "./components/LoginPage";

type View = "dashboard" | "upload" | "query";

// Mock JWT generation
const generateMockToken = (email: string) => {
  const payload = { userId: 1, email, exp: Date.now() + 24 * 60 * 60 * 1000 }; // 24-hour expiry
  return btoa(JSON.stringify(payload)); // Base64 encode for simplicity
};

// Mock authentication check
const authenticate = (email: string, password: string): boolean => {
  // Mock credentials (to be added in README)
  return email === "admin@example.com" && password === "password123";
};

const App: React.FC = () => {
  const [currentView, setCurrentView] = useState<View>("dashboard");
  const [isAuthenticated, setIsAuthenticated] = useState<boolean>(false);

  // Check for token on mount
  useEffect(() => {
    const token = localStorage.getItem("mockToken");
    if (token) {
      try {
        const payload = JSON.parse(atob(token));
        if (payload.exp > Date.now()) {
          setIsAuthenticated(true);
        } else {
          localStorage.removeItem("mockToken");
        }
      } catch {
        localStorage.removeItem("mockToken");
      }
    }
  }, []);

  const handleLogin = (email: string, password: string) => {
    if (authenticate(email, password)) {
      const token = generateMockToken(email);
      localStorage.setItem("mockToken", token);
      setIsAuthenticated(true);
    } else {
      alert("Invalid email or password"); // Replace with a better UI feedback
    }
  };

  const handleLogout = () => {
    localStorage.removeItem("mockToken");
    setIsAuthenticated(false);
    setCurrentView("dashboard");
  };

  const navigation = [
    { id: "dashboard", name: "Dashboard", icon: "📊" },
    { id: "upload", name: "Upload", icon: "📤" },
    { id: "query", name: "Query", icon: "🔍" },
  ];

  const renderView = () => {
    switch (currentView) {
      case "dashboard":
        return <Dashboard />;
      case "upload":
        return <UploadPage />;
      case "query":
        return <QueryView />;
      default:
        return <Dashboard />;
    }
  };

  if (!isAuthenticated) {
    return <LoginPage onLogin={handleLogin} />;
  }

  return (
    <div className="min-h-screen bg-gray-50">
      {/* Header */}
      <header className="bg-white shadow-sm border-b border-gray-200">
        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
          <div className="flex justify-between items-center h-16">
            <div className="flex items-center">
              <div className="flex-shrink-0">
                <h1 className="text-xl font-bold text-gray-900">
                  Legal Intel Dashboard
                </h1>
              </div>
            </div>
            <nav className="flex space-x-8">
              {navigation.map((item) => (
                <button
                  key={item.id}
                  onClick={() => setCurrentView(item.id as View)}
                  className={`flex items-center space-x-2 px-3 py-2 rounded-md text-sm font-medium transition-colors ${
                    currentView === item.id
                      ? "bg-primary-100 text-primary-700"
                      : "text-gray-500 hover:text-gray-700 hover:bg-gray-100"
                  }`}
                >
                  <span>{item.icon}</span>
                  <span>{item.name}</span>
                </button>
              ))}
              <button
                onClick={handleLogout}
                className="flex items-center space-x-2 px-3 py-2 rounded-md text-sm font-medium text-gray-500 hover:text-gray-700 hover:bg-gray-100"
              >
                <span>🚪</span>
                <span>Logout</span>
              </button>
            </nav>
          </div>
        </div>
      </header>

      {/* Main Content */}
      <main className="flex-1">{renderView()}</main>

      {/* Footer */}
      <footer className="bg-white border-t border-gray-200 mt-12">
        <div className="max-w-7xl mx-auto py-6 px-4 sm:px-6 lg:px-8">
          <div className="text-center text-sm text-gray-500">
            <p>Legal Intel Dashboard - Full Stack Legal AI Platform</p>
            <p className="mt-1">
              Built with FastAPI, React, TypeScript, and Tailwind CSS
            </p>
          </div>
        </div>
      </footer>
    </div>
  );
};

export default App;
