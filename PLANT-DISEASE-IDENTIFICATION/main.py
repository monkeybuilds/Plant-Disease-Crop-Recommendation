import streamlit as st
import tensorflow as tf
import numpy as np
import os
import matplotlib.pyplot as plt

# Get the directory where this script is located
SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))

# Disease information database
DISEASE_INFO = {
    'Apple___Apple_scab': {
        'symptoms': 'Olive-brown lesions on leaves and fruit, causing cracking and deformation',
        'cause': 'Fungal infection (Venturia inaequalis)',
        'treatment': 'Apply fungicides, remove infected leaves, improve air circulation',
        'prevention': 'Plant resistant varieties, maintain orchard hygiene'
    },
    'Apple___Black_rot': {
        'symptoms': 'Circular brown spots on leaves and fruit with concentric rings',
        'cause': 'Fungal pathogen (Phyllosticta pomigena)',
        'treatment': 'Prune infected branches, apply copper fungicides',
        'prevention': 'Remove mummified fruit, practice proper sanitation'
    },
    'Tomato___Early_blight': {
        'symptoms': 'Brown spots with concentric rings on lower leaves, yellowing',
        'cause': 'Fungal pathogen (Alternaria solani)',
        'treatment': 'Remove infected leaves, apply fungicides, improve drainage',
        'prevention': 'Avoid overhead watering, maintain spacing, crop rotation'
    },
    'Tomato___Late_blight': {
        'symptoms': 'Water-soaked spots on leaves and stems, white mold on underside',
        'cause': 'Oomycete pathogen (Phytophthora infestans)',
        'treatment': 'Apply copper or chlorothalonil fungicides, remove infected plants',
        'prevention': 'Avoid overhead irrigation, ensure good air circulation'
    },
    'Potato___Early_blight': {
        'symptoms': 'Brown/black spots with target-like rings on lower leaves',
        'cause': 'Fungal pathogen (Alternaria solani)',
        'treatment': 'Remove affected leaves, apply fungicides, improve drainage',
        'prevention': 'Use resistant varieties, practice crop rotation'
    },
    'Potato___Late_blight': {
        'symptoms': 'Watery lesions on leaves and stems, white sporulation on underside',
        'cause': 'Oomycete (Phytophthora infestans)',
        'treatment': 'Apply systemic fungicides, destroy infected plants immediately',
        'prevention': 'Use resistant varieties, avoid overhead watering'
    },
    'Corn_(maize)___Common_rust_': {
        'symptoms': 'Reddish-brown pustules on leaves, primarily on lower surface',
        'cause': 'Fungal pathogen (Puccinia sorghi)',
        'treatment': 'Apply fungicides, plant resistant hybrids',
        'prevention': 'Use rust-resistant varieties, remove volunteer corn'
    },
    'Grape___Black_rot': {
        'symptoms': 'Circular brown spots with concentric rings on leaves and fruit',
        'cause': 'Fungal pathogen (Guignardia bidwellii)',
        'treatment': 'Remove infected parts, apply fungicides during growing season',
        'prevention': 'Prune for air circulation, practice sanitation'
    },
    'Pepper,_bell___Bacterial_spot': {
        'symptoms': 'Small, dark, water-soaked spots on leaves and fruit',
        'cause': 'Bacterial pathogen (Xanthomonas species)',
        'treatment': 'Remove infected plants, apply copper bactericides',
        'prevention': 'Use disease-free seeds, avoid overhead watering'
    },
    'Squash___Powdery_mildew': {
        'symptoms': 'White powdery coating on leaves, primarily on upper surface',
        'cause': 'Fungal pathogen (Erysiphe cichoracearum)',
        'treatment': 'Apply sulfur or fungicides, remove heavily infected leaves',
        'prevention': 'Improve air circulation, avoid overhead irrigation'
    },
    'Strawberry___Leaf_scorch': {
        'symptoms': 'Red or brown necrotic areas on leaf margins',
        'cause': 'Fungal pathogen (Diplocarpon earliana)',
        'treatment': 'Remove infected leaves, apply fungicides',
        'prevention': 'Maintain plant vigor, practice good sanitation'
    },
    'Orange___Haunglongbing_(Citrus_greening)': {
        'symptoms': 'Asymmetrical yellow patches on leaves, bitter fruit',
        'cause': 'Bacterial pathogen transmitted by psyllid insects',
        'treatment': 'No cure available, focus on disease management and vector control',
        'prevention': 'Use disease-free nursery stock, control insect vectors'
    }
}

def model_prediction(test_image):
    model_path = os.path.join(SCRIPT_DIR, "trained_plant_disease_model.keras")
    model = tf.keras.models.load_model(model_path)
    image = tf.keras.preprocessing.image.load_img(test_image, target_size=(128,128))
    input_arr = tf.keras.preprocessing.image.img_to_array(image)
    input_arr = np.array([input_arr]) #convert single image to batch
    predictions = model.predict(input_arr, verbose=0)
    return predictions[0]  # Return full prediction array for confidence scores

#Sidebar
st.sidebar.title("🌾 AgriSens")
app_mode = st.sidebar.selectbox("Select Page",["HOME","DISEASE RECOGNITION"])

# import Image from pillow to open images
from PIL import Image
img_path = os.path.join(SCRIPT_DIR, "Diseases.png")
try:
    img = Image.open(img_path)
    # display image using streamlit
    st.image(img)
except Exception:
    st.warning(f"Image not found — continuing without header image.")

#Main Page
if(app_mode=="HOME"):
    st.markdown("<h1 style='text-align: center;'>🌱 SMART DISEASE DETECTION 🌱</h1>", unsafe_allow_html=True)
    st.markdown("<p style='text-align: center; color: #27ae60; font-size: 16px;'>AI-Powered Plant Disease Identification System</p>", unsafe_allow_html=True)
    
    st.markdown("---")
    st.markdown("### 📋 About This System")
    st.info("""
    AgriSens Plant Disease Detection uses advanced deep learning to identify plant diseases from leaf images.
    
    **Key Features:**
    - 🎯 Identifies 38 different plant diseases
    - 📊 Provides confidence scores for predictions
    - 💡 Offers treatment and prevention recommendations
    - ⚡ Real-time analysis from uploaded images
    
    **How to Use:**
    1. Go to **DISEASE RECOGNITION** page
    2. Upload a clear image of an affected plant leaf
    3. Click **Show Image** to preview
    4. Click **Predict** for diagnosis
    """)
    
    st.markdown("---")
    st.subheader("🌾 Supported Crops & Diseases")
    col1, col2, col3, col4 = st.columns(4)
    with col1:
        st.markdown("**🍎 Apple (3)**\n- Apple scab\n- Black rot\n- Cedar rust\n- Healthy")
    with col2:
        st.markdown("**🍅 Tomato (7)**\n- Early blight\n- Late blight\n- Leaf mold\n- Septoria spot\n- Mites\n- Mosaic virus\n- Healthy")
    with col3:
        st.markdown("**🥔 Potato (3)**\n- Early blight\n- Late blight\n- Healthy")
    with col4:
        st.markdown("**🌽 Other (8+)**\n- Corn diseases\n- Grape diseases\n- Pepper diseases\n- And more...")

#Prediction Page
elif(app_mode=="DISEASE RECOGNITION"):
    st.header("🔍 DISEASE RECOGNITION")
    st.markdown("Upload a clear image of a plant leaf for disease identification")
    
    test_image = st.file_uploader("Choose an Image:", type=['jpg', 'jpeg', 'png'])
    
    if test_image is not None:
        col1, col2 = st.columns(2)
        with col1:
            if st.button("📸 Show Image", use_container_width=True):
                st.image(test_image, caption="Uploaded Image", use_column_width=True)
        
        with col2:
            if st.button("🔬 Predict Disease", use_container_width=True):
                st.markdown("---")
                st.write("### 🔍 Analysis in Progress...")
                
                # Get predictions
                predictions = model_prediction(test_image)
                result_index = np.argmax(predictions)
                confidence = predictions[result_index]
                
                # Class names
                class_name = ['Apple___Apple_scab', 'Apple___Black_rot', 'Apple___Cedar_apple_rust', 'Apple___healthy',
                            'Blueberry___healthy', 'Cherry_(including_sour)___Powdery_mildew', 
                            'Cherry_(including_sour)___healthy', 'Corn_(maize)___Cercospora_leaf_spot Gray_leaf_spot', 
                            'Corn_(maize)___Common_rust_', 'Corn_(maize)___Northern_Leaf_Blight', 'Corn_(maize)___healthy', 
                            'Grape___Black_rot', 'Grape___Esca_(Black_Measles)', 'Grape___Leaf_blight_(Isariopsis_Leaf_Spot)', 
                            'Grape___healthy', 'Orange___Haunglongbing_(Citrus_greening)', 'Peach___Bacterial_spot',
                            'Peach___healthy', 'Pepper,_bell___Bacterial_spot', 'Pepper,_bell___healthy', 
                            'Potato___Early_blight', 'Potato___Late_blight', 'Potato___healthy', 
                            'Raspberry___healthy', 'Soybean___healthy', 'Squash___Powdery_mildew', 
                            'Strawberry___Leaf_scorch', 'Strawberry___healthy', 'Tomato___Bacterial_spot', 
                            'Tomato___Early_blight', 'Tomato___Late_blight', 'Tomato___Leaf_Mold', 
                            'Tomato___Septoria_leaf_spot', 'Tomato___Spider_mites Two-spotted_spider_mite', 
                            'Tomato___Target_Spot', 'Tomato___Tomato_Yellow_Leaf_Curl_Virus', 'Tomato___Tomato_mosaic_virus',
                            'Tomato___healthy']
                
                detected_disease = class_name[result_index]
                
                # Display main prediction
                st.markdown("---")
                st.markdown(f"<h2 style='color: #27ae60;'>✅ Detected: <span style='color: #e74c3c;'>{detected_disease.replace('___', ' - ')}</span></h2>", unsafe_allow_html=True)
                
                # Display confidence
                col1, col2, col3 = st.columns(3)
                with col1:
                    st.metric("Confidence Score", f"{confidence*100:.2f}%")
                
                # Get top 3 predictions
                top_indices = np.argsort(predictions)[-3:][::-1]
                with col2:
                    st.metric("2nd Most Likely", class_name[top_indices[1]].replace('___', ' - '))
                with col3:
                    st.metric("3rd Most Likely", class_name[top_indices[2]].replace('___', ' - '))
                
                # Display confidence distribution
                st.markdown("---")
                st.subheader("📊 Confidence Distribution (Top 10)")
                
                top_10_indices = np.argsort(predictions)[-10:][::-1]
                top_10_classes = [class_name[i].replace('___', ' - ') for i in top_10_indices]
                top_10_scores = [predictions[i]*100 for i in top_10_indices]
                
                fig, ax = plt.subplots(figsize=(10, 6))
                colors = ['#e74c3c' if i == 0 else '#3498db' for i in range(len(top_10_classes))]
                ax.barh(top_10_classes, top_10_scores, color=colors)
                ax.set_xlabel('Confidence (%)', fontweight='bold')
                ax.set_title('Top 10 Disease Predictions', fontweight='bold')
                ax.set_xlim(0, 100)
                for i, v in enumerate(top_10_scores):
                    ax.text(v + 1, i, f'{v:.1f}%', va='center', fontweight='bold')
                plt.tight_layout()
                st.pyplot(fig)
                
                # Display disease information
                if detected_disease in DISEASE_INFO:
                    st.markdown("---")
                    st.subheader(f"ℹ️ Disease Information: {detected_disease.replace('___', ' - ')}")
                    
                    info = DISEASE_INFO[detected_disease]
                    
                    col1, col2 = st.columns(2)
                    
                    with col1:
                        st.markdown("**🔍 Symptoms**")
                        st.write(info['symptoms'])
                        st.markdown("**🦠 Cause**")
                        st.write(info['cause'])
                    
                    with col2:
                        st.markdown("**💊 Treatment**")
                        st.write(info['treatment'])
                        st.markdown("**🛡️ Prevention**")
                        st.write(info['prevention'])
                
                st.success("✅ Analysis Complete!")