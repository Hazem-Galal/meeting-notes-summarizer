# Run Streamlit App

## Quick Start (3 steps)

### 1. Install Streamlit
```bash
pip install streamlit requests
```

Or use the requirements file:
```bash
pip install -r requirements-streamlit.txt
```

### 2. Run the App
```bash
streamlit run streamlit_app.py
```

### 3. Open in Browser
The app will automatically open at: `http://localhost:8501`

## Features

✨ **Beautiful UI**
- Responsive design (works on PC and mobile)
- Modern gradient styling
- Clean, professional layout

📊 **Smart Features**
- Character/word counter
- Sample transcript loader
- Real-time validation
- Auto-scroll to results

💾 **Export Options**
- Download as JSON
- Download as Text
- Copy to clipboard

📱 **Mobile Friendly**
- Fully responsive
- Touch-optimized
- Works on all devices

## Usage

1. **Enter Meeting Title** (optional)
2. **Paste Transcript** in the text area
3. **Click "Generate Summary"**
4. **View Results** with structured sections
5. **Export** in your preferred format

## Quick Actions

- **Load Sample**: Try with example transcript
- **Clear All**: Reset the form
- **Show JSON**: View raw API response

## Sidebar Features

- **Statistics**: Character and word count
- **Settings**: Toggle JSON view and auto-scroll
- **About**: App information

## Keyboard Shortcuts

- `Ctrl + Enter`: Submit form (when in text area)
- `R`: Rerun app
- `C`: Clear cache

## Customization

Edit `streamlit_app.py` to customize:
- Colors and styling (CSS section)
- API endpoint
- Sample transcript
- Layout and features

## Deploy Online (Optional)

### Deploy to Streamlit Cloud (Free)

1. Push code to GitHub
2. Go to https://share.streamlit.io
3. Connect your GitHub repo
4. Deploy!

Your app will be live at: `https://your-app.streamlit.app`

### Deploy to Other Platforms

- **Heroku**: Use `Procfile`
- **AWS EC2**: Run with `nohup streamlit run streamlit_app.py &`
- **Docker**: Create Dockerfile with Streamlit

## Troubleshooting

### Port already in use
```bash
streamlit run streamlit_app.py --server.port 8502
```

### Can't connect to API
- Check API endpoint in `streamlit_app.py`
- Verify API Gateway is deployed
- Check CORS settings

### Slow performance
- Reduce transcript size
- Check internet connection
- Verify AWS Bedrock is responding

## Advanced Options

### Run on specific port
```bash
streamlit run streamlit_app.py --server.port 8080
```

### Run on network (access from other devices)
```bash
streamlit run streamlit_app.py --server.address 0.0.0.0
```

### Disable auto-reload
```bash
streamlit run streamlit_app.py --server.runOnSave false
```

## Mobile Access

1. Run app on your PC
2. Find your PC's IP address:
   - Windows: `ipconfig`
   - Mac/Linux: `ifconfig`
3. On mobile, open: `http://YOUR-PC-IP:8501`

Make sure both devices are on the same network!

## Production Deployment

For production use:
1. Set up proper authentication
2. Use environment variables for API endpoint
3. Add rate limiting
4. Enable HTTPS
5. Monitor with logging

## Stop the App

Press `Ctrl + C` in the terminal where Streamlit is running.

---

**That's it!** Your meeting summarizer is now running with a beautiful web interface! 🎉
