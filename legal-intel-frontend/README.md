# Legal Intel Frontend

A modern React-based frontend application for the Legal Intel platform, providing an intuitive interface for document upload, natural language querying, and dashboard analytics.

[![React](https://img.shields.io/badge/React-18-blue.svg)](https://reactjs.org/)
[![TypeScript](https://img.shields.io/badge/TypeScript-4.9-blue.svg)](https://www.typescriptlang.org/)
[![Tailwind CSS](https://img.shields.io/badge/Tailwind%20CSS-3.0-38B2AC.svg)](https://tailwindcss.com/)
[![License](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)

## 🚀 Overview

Legal Intel Frontend delivers powerful document analysis capabilities through a modern web interface. Built with React 18 and TypeScript, it provides seamless document processing, natural language querying, and real-time analytics visualization for legal professionals.

## ✨ Features

- **Document Upload**: Drag-and-drop interface for PDF and DOCX files
- **Natural Language Querying**: Search documents using plain English
- **Interactive Dashboard**: Real-time analytics and visualizations
- **Responsive Design**: Works on desktop, tablet, and mobile devices
- **Modern UI**: Clean, professional interface with Tailwind CSS
- **Real-time Updates**: Live data updates and progress indicators

## 🛠️ Tech Stack

- **Framework**: React 18 with TypeScript
- **Styling**: Tailwind CSS
- **Charts**: Recharts for data visualization
- **File Upload**: React Dropzone
- **HTTP Client**: Axios
- **Build Tool**: Create React App
- **Package Manager**: npm

## 📋 Prerequisites

- Node.js 16+ and npm
- Modern web browser (Chrome, Firefox, Safari, Edge)

## 🚀 Quick Start

### Installation

```bash
# Clone the repository
git clone <repository-url>
cd legal-intel-frontend

# Install dependencies
npm install
```

### Configuration

Create a `.env` file in the frontend directory:

```env
REACT_APP_API_URL=http://localhost:8000
REACT_APP_ENVIRONMENT=development
```

### Running the Application

```bash
# Development mode
npm start
```

The application will open automatically at: `http://localhost:3000`

```bash
# Production build
npm run build
```

## 🔐 Authentication

Default login credentials:

```
Email: admin@example.com
Password: password123
```

**Access Steps:**
1. Open http://localhost:3000 in your browser
2. Enter the email and password above
3. Click "Sign In" to access the dashboard
4. Use the "Logout" button in the navigation bar to sign out

## 🧪 Testing

```bash
# Run all tests
npm test

# Run tests in watch mode
npm test -- --watch

# Run tests with coverage
npm test -- --coverage
```

## 📁 Project Architecture

```
legal-intel-frontend/
├── public/
│   ├── index.html
│   └── favicon.ico
├── src/
│   ├── components/
│   │   ├── Dashboard.tsx           # Main dashboard component
│   │   ├── UploadPage.tsx          # Document upload interface
│   │   ├── QueryView.tsx           # Natural language query interface
│   │   └── common/                 # Reusable components
│   ├── services/
│   │   └── api.ts                  # API service functions
│   ├── types/
│   │   └── index.ts                # TypeScript type definitions
│   ├── App.tsx                     # Main application component
│   ├── index.tsx                   # Application entry point
│   └── index.css                   # Global styles and Tailwind imports
├── package.json
├── tailwind.config.js              # Tailwind CSS configuration
├── tsconfig.json                   # TypeScript configuration
└── README.md                       # This file
```

## 🧩 Core Components

### Dashboard Component
**Location**: `src/components/Dashboard.tsx`

Displays aggregated analytics and visualizations:
- Agreement type distribution (pie chart)
- Jurisdiction breakdown (bar chart)
- Industry categorization (pie chart)
- Geography distribution (bar chart)
- Recent documents table

**Props**: None  
**State**: Dashboard data, loading state, error state

### UploadPage Component
**Location**: `src/components/UploadPage.tsx`

Handles document upload functionality:
- Drag-and-drop file upload
- Multiple file selection
- Upload progress indicators
- File validation
- Success/error feedback

**Props**: None  
**State**: Upload progress, selected files, upload status

### QueryView Component
**Location**: `src/components/QueryView.tsx`

Natural language query interface:
- Query input field
- Search suggestions
- Results table with dynamic columns
- Export functionality
- Query history

**Props**: None  
**State**: Query text, search results, loading state

## 🔌 API Integration

### Service Layer
**Location**: `src/services/api.ts`

Handles all backend communication:

```typescript
// Upload documents
export const uploadDocuments = (files: File[]): Promise<UploadResponse>

// Process natural language query
export const processQuery = (query: string): Promise<QueryResponse>

// Get dashboard data
export const getDashboardData = (): Promise<DashboardData>

// Get all documents
export const getAllDocuments = (): Promise<DocumentsResponse>
```

### Type Definitions
**Location**: `src/types/index.ts`

```typescript
interface Document {
  id: number;
  filename: string;
  agreement_type: string;
  governing_law: string;
  geography: string;
  industry: string;
  created_at: string;
}

interface QueryResponse {
  results: Document[];
  total_count: number;
}

interface DashboardData {
  agreement_types: Record<string, number>;
  jurisdictions: Record<string, number>;
  industries: Record<string, number>;
  geographies: Record<string, number>;
  recent_documents: Document[];
}
```

## 📖 Usage Guide

### Document Upload Workflow
1. Navigate to the Upload page
2. Drag and drop PDF/DOCX files or click to browse
3. Review selected files
4. Click "Upload Documents"
5. Monitor upload progress
6. View success confirmation

### Document Querying Workflow
1. Navigate to the Query page
2. Enter a natural language query (e.g., "Show me all UAE agreements")
3. Press Enter or click Search
4. View results in the table
5. Use filters to refine results
6. Export results if needed

### Dashboard Analytics Workflow
1. Navigate to the Dashboard page
2. View aggregated statistics
3. Interact with charts (hover for details)
4. Browse recent documents
5. Click on chart segments for filtering

## 🎨 Styling System

### Tailwind CSS Implementation

Common utility classes used throughout the application:

```css
/* Layout */
.container, .flex, .grid, .p-4, .m-2

/* Colors */
.bg-white, .text-gray-900, .border-gray-300

/* Components */
.card, .btn-primary, .input-field

/* Responsive */
.md:grid-cols-2, .lg:grid-cols-3
```

### Custom Component Styles
**Location**: `src/index.css`

```css
.btn-primary {
  @apply bg-primary-600 hover:bg-primary-700 text-white font-medium py-2 px-4 rounded-lg transition-colors duration-200;
}

.card {
  @apply bg-white rounded-lg shadow-md p-6;
}

.input-field {
  @apply w-full px-3 py-2 border border-gray-300 rounded-md focus:outline-none focus:ring-2 focus:ring-primary-500 focus:border-transparent;
}
```

### Test Structure

```
src/
├── __tests__/
│   ├── components/
│   │   ├── Dashboard.test.tsx
│   │   ├── UploadPage.test.tsx
│   │   └── QueryView.test.tsx
│   └── services/
│       └── api.test.ts
```

## 💻 Development Workflow

### Adding New Components
1. Create component file in `src/components/`
2. Add TypeScript interfaces in `src/types/`
3. Import and use in `App.tsx`
4. Add tests in `src/__tests__/`

### Adding New API Endpoints
1. Add function in `src/services/api.ts`
2. Add TypeScript types in `src/types/index.ts`
3. Use in components
4. Add error handling

### Styling Guidelines
- Use Tailwind CSS classes when possible
- Create custom classes for reusable components
- Follow responsive design principles
- Maintain consistent spacing and colors

## 🚀 Production Deployment

### Build Process

```bash
# Create production build
npm run build
```

### Static Hosting Deployment

```bash
# Deploy to Netlify
npm run build
netlify deploy --prod --dir=build

# Deploy to Vercel
npm run build
vercel --prod
```

### Production Environment Variables

```env
REACT_APP_API_URL=https://your-api-domain.com
REACT_APP_ENVIRONMENT=production
```

## ⚡ Performance Optimization

### Code Splitting Strategy
- Components are lazy-loaded where appropriate
- Large dependencies are split into separate chunks

### Bundle Analysis

```bash
# Analyze bundle size
npm run build
npx serve -s build
```

### Performance Monitoring
- Use React DevTools Profiler
- Monitor bundle size with webpack-bundle-analyzer
- Track Core Web Vitals

## 🐛 Troubleshooting

### Common Development Issues

**Port Conflicts**
```bash
# Kill process on port 3000
lsof -ti:3000 | xargs kill -9  # macOS/Linux
netstat -ano | findstr :3000   # Windows

# Use alternative port
PORT=3001 npm start
```

**Build Errors**
```bash
# Clear cache and reinstall
rm -rf node_modules package-lock.json
npm install
```

**API Connection Issues**
- Ensure backend is running on `http://localhost:8000`
- Check CORS configuration in backend
- Verify API endpoints are correct

**TypeScript Errors**
```bash
# Check TypeScript configuration
npx tsc --noEmit
```

## 🌐 Browser Compatibility

- Chrome 90+
- Firefox 88+
- Safari 14+
- Edge 90+

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests for new functionality
5. Ensure all tests pass
6. Submit a pull request

## 📄 License

This project is licensed under the MIT License.