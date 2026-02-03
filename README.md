# Streamlit Sentiment Analysis App 🚀

A Streamlit-based product sentiment analysis web application using TextBlob.
The app calculates customer satisfaction percentage from product reviews.

## 🔧 Tech Stack
- Python
- Streamlit
- TextBlob
- Docker
- AWS EC2

## 🐳 Run with Docker
```bash
docker build -t product-sentiment .
docker run -p 8501:8501 product-sentiment

☁️ AWS Deployment

The application is deployed on AWS EC2 and accessible via the instance’s public IP on port 8501.

⚠️ Notes
.pem files are excluded for security reasons.


Save it.

---

# ✅ STEP 3: Create `.gitignore` (IMPORTANT)

Create a file named **`.gitignore`** and add:

```gitignore
*.pem
__pycache__/
.env

