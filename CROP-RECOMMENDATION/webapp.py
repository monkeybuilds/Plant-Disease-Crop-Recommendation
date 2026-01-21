## Importing necessary libraries for the web app
import streamlit as st
import numpy as np
import pandas as pd
from sklearn.ensemble import RandomForestClassifier
import pickle
import os
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.metrics import classification_report
from sklearn import metrics
from sklearn import tree
from sklearn.metrics import accuracy_score
import warnings
warnings.filterwarnings('ignore')
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder

# Get the directory where this script is located
SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))

# Display Images
# import Image from pillow to open images
from PIL import Image
img_path = os.path.join(SCRIPT_DIR, "crop.png")
try:
    img = Image.open(img_path)
    # display image using streamlit
    # width is used to set the width of an image
    st.image(img)
except Exception:
    st.warning(f"Image 'crop.png' not found — continuing without header image.")

csv_path = os.path.join(SCRIPT_DIR, 'Crop_recommendation.csv')
df= pd.read_csv(csv_path)

#features = df[['temperature', 'humidity', 'ph', 'rainfall']]
X = df[['N', 'P','K','temperature', 'humidity', 'ph', 'rainfall']]
y = df['label']
labels = df['label']

# Split the data into training and testing sets
Xtrain, Xtest, Ytrain, Ytest = train_test_split(X, y, test_size=0.3, random_state=42)
RF = RandomForestClassifier(n_estimators=20, random_state=5)
RF.fit(Xtrain,Ytrain)
predicted_values = RF.predict(Xtest)
accuracy = metrics.accuracy_score(Ytest, predicted_values)


# Function to load and display an image of the predicted crop
def show_crop_image(crop_name):
    # Assuming we have a directory named 'crop_images' with images named as 'crop_name.jpg'
    image_path = os.path.join('crop_images', crop_name.lower()+'.jpg')
    if os.path.exists(image_path):
        st.image(image_path, caption=f"Recommended crop: {crop_name}", use_column_width=True)
    else:
        st.error("Image not found for the predicted crop.")


import pickle
# Dump the trained Naive Bayes classifier with Pickle
RF_pkl_filename = os.path.join(SCRIPT_DIR, 'RF.pkl')
# Open the file to save as pkl file
RF_Model_pkl = open(RF_pkl_filename, 'wb')
pickle.dump(RF, RF_Model_pkl)
# Close the pickle instances
RF_Model_pkl.close()


#model = pickle.load(open('RF.pkl', 'rb'))
RF_Model_pkl=pickle.load(open(RF_pkl_filename,'rb'))

## Function to make predictions
def predict_crop(nitrogen, phosphorus, potassium, temperature, humidity, ph, rainfall):
    # # Making predictions using the model
    prediction = RF_Model_pkl.predict(np.array([nitrogen, phosphorus, potassium, temperature, humidity, ph, rainfall]).reshape(1, -1))
    return prediction

## Streamlit code for the web app interface
def main():  
    # # Setting the title of the web app
    st.markdown("<h1 style='text-align: center;'>🌾 SMART CROP RECOMMENDATIONS 🌾</h1>", unsafe_allow_html=True)
    st.markdown("<p style='text-align: center; color: #27ae60; font-size: 16px;'>AI-Powered Crop Selection System</p>", unsafe_allow_html=True)
    
    st.sidebar.title("🌾 AgriSens")
    st.sidebar.markdown("---")
    
    # # Input fields for the user to enter the environmental factors
    st.sidebar.header("📊 Enter Soil & Weather Details")
    nitrogen = st.sidebar.number_input("🧪 Nitrogen (N) mg/kg", min_value=0.0, max_value=140.0, value=50.0, step=0.1)
    phosphorus = st.sidebar.number_input("🧪 Phosphorus (P) mg/kg", min_value=0.0, max_value=145.0, value=50.0, step=0.1)
    potassium = st.sidebar.number_input("🧪 Potassium (K) mg/kg", min_value=0.0, max_value=205.0, value=100.0, step=0.1)
    temperature = st.sidebar.number_input("🌡️ Temperature (°C)", min_value=0.0, max_value=51.0, value=25.0, step=0.1)
    humidity = st.sidebar.number_input("💧 Humidity (%)", min_value=0.0, max_value=100.0, value=60.0, step=0.1)
    ph = st.sidebar.number_input("⚗️ Soil pH Level", min_value=0.0, max_value=14.0, value=7.0, step=0.1)
    rainfall = st.sidebar.number_input("🌧️ Rainfall (mm)", min_value=0.0, max_value=500.0, value=200.0, step=0.1)
    
    st.sidebar.markdown("---")
    
    # # Validate inputs and make prediction
    inputs = np.array([[nitrogen, phosphorus, potassium, temperature, humidity, ph, rainfall]])
    
    col1, col2 = st.sidebar.columns(2)
    with col1:
        predict_btn = st.button("🎯 Predict Crop", use_container_width=True)
    with col2:
        show_analysis = st.checkbox("📈 Show Analysis", value=False)
    
    if predict_btn:
        if not inputs.any() or np.isnan(inputs).any() or (inputs == 0).all():
            st.error("❌ Please fill in all input fields with valid values before predicting.")
        else:
            prediction = predict_crop(nitrogen, phosphorus, potassium, temperature, humidity, ph, rainfall)
            
            # Display prediction with styling
            st.markdown("---")
            col1, col2 = st.columns([2, 1])
            with col1:
                st.markdown(f"<h2 style='color: #27ae60;'>✅ Recommended Crop: <span style='color: #f39c12;'>{prediction[0].upper()}</span></h2>", unsafe_allow_html=True)
            
            # Show crop info if available
            if prediction[0].lower() in CROP_INFO:
                info = CROP_INFO[prediction[0].lower()]
                st.markdown("---")
                st.subheader(f"📋 Details for {prediction[0].upper()}")
                col1, col2, col3, col4 = st.columns(4)
                with col1:
                    st.metric("Season", info['season'])
                with col2:
                    st.metric("pH Range", info['ph_range'])
                with col3:
                    st.metric("Water Need", info['water'].split('(')[0].strip())
                with col4:
                    st.write(f"**Description**\n{info['description'][:50]}...")
            
            # Show parameter visualization
            if show_analysis:
                st.markdown("---")
                st.subheader("📊 Input Parameters Analysis")
                fig = plot_input_distribution(nitrogen, phosphorus, potassium, temperature, humidity, ph, rainfall)
                st.pyplot(fig)
                
                # Show model accuracy
                st.info(f"🎯 Model Accuracy: {accuracy*100:.2f}%")
    
    # Show instructions when no prediction yet
    if not predict_btn:
        st.markdown("---")
        st.info("👈 Enter soil and weather parameters in the sidebar and click **Predict Crop** to get AI-powered crop recommendations!")
        
        # Quick examples
        st.subheader("📝 Example Scenarios")
        col1, col2, col3 = st.columns(3)
        
        with col1:
            if st.button("🌾 Rice Scenario"):
                st.write("**Ideal conditions for Rice:**")
                st.write("- N: 80, P: 40, K: 40")
                st.write("- Temp: 25°C, Humidity: 80%")
                st.write("- pH: 6.5, Rainfall: 150mm")
        
        with col2:
            if st.button("🌽 Wheat Scenario"):
                st.write("**Ideal conditions for Wheat:**")
                st.write("- N: 100, P: 60, K: 40")
                st.write("- Temp: 20°C, Humidity: 60%")
                st.write("- pH: 7.5, Rainfall: 80mm")
        
        with col3:
            if st.button("🌽 Maize Scenario"):
                st.write("**Ideal conditions for Maize:**")
                st.write("- N: 120, P: 60, K: 40")
                st.write("- Temp: 23°C, Humidity: 70%")
                st.write("- pH: 6.5, Rainfall: 120mm")


# Crop information database
CROP_INFO = {
    'rice': {'season': 'Kharif', 'ph_range': '5.5-7.5', 'water': 'High (1200-1500 mm)', 'description': 'Primary staple crop, requires flooded fields'},
    'maize': {'season': 'Kharif/Rabi', 'ph_range': '5.5-7.5', 'water': 'Medium (500-750 mm)', 'description': 'Versatile cereal crop, good for animal feed'},
    'wheat': {'season': 'Rabi', 'ph_range': '6.0-8.5', 'water': 'Low (400-500 mm)', 'description': 'Winter crop, important food grain'},
    'sugarcane': {'season': 'Year-round', 'ph_range': '5.5-7.5', 'water': 'High (1500-2250 mm)', 'description': 'Long duration crop, produces sugar and biofuel'},
    'cotton': {'season': 'Kharif', 'ph_range': '6.0-8.5', 'water': 'Medium (600-900 mm)', 'description': 'Fiber crop, requires hot climate'},
    'chickpea': {'season': 'Rabi', 'ph_range': '7.0-8.5', 'water': 'Low (300-500 mm)', 'description': 'Protein-rich legume, improves soil'},
    'kidneybeans': {'season': 'Kharif', 'ph_range': '6.0-7.5', 'water': 'Low (400-600 mm)', 'description': 'Legume crop, good protein source'},
    'pigeonpea': {'season': 'Kharif', 'ph_range': '6.0-8.5', 'water': 'Low (600-900 mm)', 'description': 'Perennial legume, nitrogen-fixing'},
    'mothbeans': {'season': 'Kharif', 'ph_range': '6.0-8.0', 'water': 'Very Low (300-400 mm)', 'description': 'Drought-resistant pulse crop'},
    'mungbean': {'season': 'Kharif', 'ph_range': '6.0-7.5', 'water': 'Low (400-600 mm)', 'description': 'Short-duration legume, quick maturity'},
    'blackgram': {'season': 'Kharif', 'ph_range': '6.0-8.5', 'water': 'Medium (500-750 mm)', 'description': 'Pulse crop, rich in protein'},
    'lentil': {'season': 'Rabi', 'ph_range': '6.0-8.5', 'water': 'Low (250-400 mm)', 'description': 'Winter pulse, highly nutritious'},
    'pomegranate': {'season': 'Year-round', 'ph_range': '5.5-8.5', 'water': 'Low-Medium (400-600 mm)', 'description': 'Perennial fruit, drought-tolerant'},
    'banana': {'season': 'Year-round', 'ph_range': '5.5-7.5', 'water': 'High (1500-2250 mm)', 'description': 'Tropical fruit, fast-growing'},
}

def show_crop_recommendations():
    """Show all available crops and their info"""
    st.sidebar.header("📚 Crop Database")
    if st.sidebar.checkbox("View All Crops"):
        st.subheader("Available Crops Information")
        for crop, info in CROP_INFO.items():
            with st.expander(f"🌾 {crop.upper()}"):
                col1, col2 = st.columns(2)
                with col1:
                    st.write(f"**Season**: {info['season']}")
                    st.write(f"**pH Range**: {info['ph_range']}")
                with col2:
                    st.write(f"**Water Need**: {info['water']}")
                st.write(f"**Description**: {info['description']}")

def plot_input_distribution(nitrogen, phosphorus, potassium, temperature, humidity, ph, rainfall):
    """Create visualization of input parameters"""
    fig, axes = plt.subplots(2, 4, figsize=(14, 8))
    fig.suptitle('Input Parameters Distribution', fontsize=16, fontweight='bold')
    
    params = [
        ('Nitrogen', nitrogen, 140),
        ('Phosphorus', phosphorus, 145),
        ('Potassium', potassium, 205),
        ('Temperature (°C)', temperature, 51),
        ('Humidity (%)', humidity, 100),
        ('pH Level', ph, 14),
        ('Rainfall (mm)', rainfall, 500),
    ]
    
    axes_flat = axes.flatten()
    for idx, (name, value, max_val) in enumerate(params):
        ax = axes_flat[idx]
        ax.barh([0], [value], color='#2ecc71', height=0.5)
        ax.set_xlim(0, max_val)
        ax.set_title(name, fontweight='bold')
        ax.set_yticks([])
        ax.text(value/2, 0, f'{value:.1f}', ha='center', va='center', color='white', fontweight='bold')
    
    # Hide the last subplot
    axes_flat[-1].axis('off')
    
    plt.tight_layout()
    return fig

## Running the main function
if __name__ == '__main__':
    main()
    show_crop_recommendations()

