import streamlit as st
from textblob import TextBlob

def analyze_product_sentiment(text):
    # Basic check for product-related keywords to filter intent
    product_keywords = ["quality", "shipping", "price", "bought", "item", "product", "material", "size"]
    is_product_related = any(word in text.lower() for word in product_keywords)
    
    analysis = TextBlob(text)
    polarity = analysis.sentiment.polarity
    
    # Convert -1 to 1 range into 0% to 100%
    sentiment_percentage = ((polarity + 1) / 2) * 100
    
    return sentiment_percentage, is_product_related

st.set_page_config(page_title="Product Review Pro", page_icon="📦")

st.title("📦 Product Sentiment Analyzer")
st.write("Enter your product feedback to calculate the customer satisfaction percentage.")

user_input = st.text_area("Product Review:", placeholder="e.g., The build quality is amazing but the shipping was slow...")

if st.button("Calculate Score"):
    if user_input:
        score, is_valid = analyze_product_sentiment(user_input)
        
        if not is_valid:
            st.warning("⚠️ This doesn't look like a product review. Please include details about the item, price, or quality.")
        
        # Displaying the Results
        st.divider()
        st.subheader(f"Customer Satisfaction: {score:.1f}%")
        
        # Color coding the progress bar
        if score > 70:
            st.success("Highly Positive Feedback!")
            st.progress(score / 100)
        elif score < 40:
            st.error("Negative Feedback Detected.")
            st.progress(score / 100)
        else:
            st.warning("Neutral/Mixed Feedback.")
            st.progress(score / 100)
            
    else:
        st.info("Please enter a review to analyze.")