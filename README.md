# 🧠 AI Disease Predictor

A smart healthcare assistant that uses Artificial Intelligence to analyze symptoms and predict potential diseases. Built with Streamlit, Python, and Machine Learning.

## 🌟 Features

- **🤖 AI-Powered Predictions**: Advanced ML models trained on medical data
- **🏥 Hospital Finder**: Find nearby hospitals with complete addresses and map navigation
- **📊 Health Reports**: Download detailed PDF reports with disease trends
- **🔐 User Authentication**: Secure login/signup system
- **📱 Fully Responsive**: Works on all devices (mobile, tablet, desktop)

## 🚀 Quick Start

### Local Development

1. **Clone the repository**
   ```bash
   git clone <your-repo-url>
   cd "Disease predictor"
   ```

2. **Create and activate virtual environment**
   ```bash
   python -m venv disease_env
   disease_env\Scripts\activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   pip install -r packages.txt
   ```

4. **Run the application**
   ```bash
   streamlit run app.py
   ```

5. **Open in browser**
   - Navigate to `http://localhost:8501`

## 📁 Project Structure

```
Disease predictor/
├── app.py                 # Main application
├── model.py               # Disease prediction model
├── auth.py                # Authentication functions
├── db.py                  # Database connection
├── ui_style.py            # Custom CSS styling
├── hospitals_data.py      # Hospital database
├── requirements.txt       # Python dependencies
├── packages.txt           # Additional packages for Streamlit Cloud
├── user_history.db        # SQLite database
└── README.md             # This file
```

## 🛠️ Deployment Options

### Option 1: Streamlit Cloud (Recommended)

Streamlit Cloud is the easiest way to deploy your Streamlit app for free.

1. **Push to GitHub**
   ```bash
   git init
   git add .
   git commit -m "Initial commit"
   git remote add origin <your-github-repo-url>
   git push -u origin main
   ```

2. **Deploy on Streamlit Cloud**
   - Go to [share.streamlit.io](https://share.streamlit.io)
   - Sign in with GitHub
   - Click "New app"
   - Select your repository and branch
   - Set main file path: `app.py`
   - Click "Deploy"

3. **Your app is live!**
   - You'll get a public URL like: `https://yourapp-name.streamlit.app`

### Option 2: Heroku

1. **Create Procfile**
   ```
   web: streamlit run app.py --server.port=$PORT --server.address=0.0.0.0
   ```

2. **Deploy to Heroku**
   ```bash
   heroku create your-app-name
   git push heroku main
   ```

### Option 3: Docker

1. **Create Dockerfile**
   ```dockerfile
   FROM python:3.9-slim
   WORKDIR /app
   COPY requirements.txt .
   RUN pip install -r requirements.txt
   COPY . .
   EXPOSE 8501
   CMD streamlit run app.py --server.port=8501 --server.address=0.0.0.0
   ```

2. **Build and run**
   ```bash
   docker build -t disease-predictor .
   docker run -p 8501:8501 disease-predictor
   ```

## 🔧 Configuration

### Environment Variables (if needed)

Create a `.streamlit/config.toml` for production settings:

```toml
[server]
port = 8501
enableCORS = false
enableXsrfProtection = false

[browser]
gatherUsageStats = false
```

## 📝 API Keys

If you plan to use external APIs (Google Maps, etc.):
1. Create a `.env` file
2. Add your API keys
3. Add `.env` to `.gitignore`

## 🐛 Troubleshooting

### Issue: App not loading
- Check if all dependencies are installed
- Verify `requirements.txt` is up to date

### Issue: Database errors
- Ensure `user_history.db` exists and has proper permissions

### Issue: Module not found
- Activate your virtual environment
- Reinstall dependencies: `pip install -r requirements.txt`

## 📄 License

This project is open source and available under the MIT License.

## 👥 Contributors

- Your Name

## 📧 Contact

For support: support@aidiseasepredictor.com

