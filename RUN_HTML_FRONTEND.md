# Run HTML Frontend

## Quick Start

### Option 1: Simple HTTP Server (Python)
```bash
cd frontend
python -m http.server 8000
```
Then open: http://localhost:8000

### Option 2: Direct File Open
Just double-click `frontend/index.html` to open in your browser.

Note: Some features may not work due to CORS restrictions when opening directly.

### Option 3: Live Server (VS Code)
1. Install "Live Server" extension in VS Code
2. Right-click `frontend/index.html`
3. Select "Open with Live Server"

## Features

✅ **New Professional Color Scheme**
- Light blue gradient background
- Blue header (instead of purple)
- White cards with subtle shadows
- Better contrast and readability

✅ **S3 Save Functionality**
- Checkbox to save to S3
- Shows S3 file paths after save
- Yellow/gold card for S3 storage info
- Clear success message

✅ **Improved Design**
- Cleaner, more professional look
- Better spacing and shadows
- Improved mobile responsiveness
- Modern color palette

## Color Scheme

- **Background**: Light blue gradient (#f5f7fa to #c3cfe2)
- **Header**: Professional blue (#2563eb to #1e40af)
- **Primary Button**: Blue gradient
- **Action Items**: Light blue background
- **S3 Card**: Yellow/gold gradient
- **Cards**: Pure white with shadows

## Test S3 Save

1. Open the frontend
2. Check "Save transcript and summary to S3"
3. Enter a transcript
4. Click "Generate Summary"
5. If S3 is configured, you'll see the storage paths

## Mobile Access

1. Run on PC: `python -m http.server 8000`
2. Find PC IP: `ipconfig`
3. On phone: `http://YOUR-PC-IP:8000`

## Troubleshooting

### API not responding
- Check API endpoint in `frontend/app.js`
- Verify Lambda is deployed
- Check CORS settings

### S3 not saving
- Verify S3 bucket is configured in Lambda
- Check Lambda environment variables
- Ensure IAM permissions are set

### Styling issues
- Clear browser cache (Ctrl+F5)
- Check browser console for errors
- Try different browser

## Customization

Edit these files to customize:
- `frontend/styles.css` - Colors and styling
- `frontend/app.js` - Functionality and API endpoint
- `frontend/index.html` - Structure and content

Enjoy your new professional frontend! 🎨
