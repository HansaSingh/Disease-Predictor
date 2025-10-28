import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import requests
from datetime import datetime
from fpdf import FPDF
from io import BytesIO

from db import conn, c
from auth import login, signup
from model import simple_model, symptom_list
from ui_style import inject_custom_css
from hospitals_data import get_hospitals_for_city

# --- Page Setup ---
st.set_page_config(page_title="AI Disease Predictor", page_icon="🧠", layout="wide")
inject_custom_css()

# --- Session Variables ---
if "user_id" not in st.session_state:
    st.session_state.user_id = None
if "username" not in st.session_state:
    st.session_state.username = None
if "active_page" not in st.session_state:
    st.session_state.active_page = "Home"

# --- Header ---
st.markdown("""
<div style="background: linear-gradient(90deg, #4A148C, #7B1FA2); color: white; padding: 20px; border-radius: 10px; margin-bottom: 20px;">
    <h1 style="margin: 0; font-size: clamp(20px, 5vw, 32px);">🧠 AI Disease Predictor</h1>
    <p style="margin: 5px 0 0 0; opacity: 0.9; font-size: clamp(12px, 2.5vw, 16px);">Smart Healthcare Assistant</p>
</div>
""", unsafe_allow_html=True)

# --- Page Navigation Logic ---
page = st.sidebar.radio("Navigate to:", ["Home", "Disease Predictor", "Nearby Hospitals", "Reports", "About Us", "Login / Signup"])

# ----------------------------------------------------
# ------------------- HOME PAGE ----------------------
# ----------------------------------------------------
if page == "Home":
    st.markdown("""
    <div style="text-align: center; margin-bottom: 40px;">
        <h1 style="font-size: clamp(24px, 5vw, 48px); margin-bottom: 10px;">Welcome to <span style="color: #7B1FA2;">AI Disease Predictor</span> 🩺</h1>
        <p style="font-size: clamp(14px, 2.5vw, 20px); color: #666;">Your smart healthcare assistant powered by cutting-edge AI technology</p>
    </div>
    """, unsafe_allow_html=True)
    
    st.markdown("---")
    
    st.markdown("""
    <div style="background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); padding: 30px; border-radius: 15px; color: white; margin-bottom: 30px;">
        <h2 style="color: white; margin-top: 0;">🚀 What We Offer</h2>
        <p style="font-size: 18px; opacity: 0.95;">
            Our advanced AI system helps you identify potential diseases by analyzing your symptoms instantly. 
            Using state-of-the-art Machine Learning algorithms trained on extensive medical data, we provide 
            accurate preliminary diagnoses and comprehensive healthcare guidance.
        </p>
    </div>
    """, unsafe_allow_html=True)
    
    st.markdown("### ✨ Key Features")
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.markdown("""
        <div style="background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); padding: 25px; 
        margin-bottom: 20px;
        border-radius: 15px; box-shadow: 0 4px 6px rgba(0,0,0,0.1); height: 100%;">
            <h3 style="color: #7B1FA2;">🔍 Smart Predictions</h3>
            <p>Advanced ML models analyze multiple symptoms to predict possible illnesses with high accuracy. 
            Our algorithm considers symptom patterns, severity, and medical history.</p>
            <ul style="text-align: left; padding-left: 20px;">
                <li>Real-time disease prediction</li>
                <li>Multi-symptom analysis</li>
                <li>Medical-grade accuracy</li>
            </ul>
        </div>
        """, unsafe_allow_html=True)
    
    with col2:
        st.markdown("""
        <div style="background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); padding: 25px;
        margin-bottom: 20px;
         border-radius: 15px; box-shadow: 0 4px 6px rgba(0,0,0,0.1); height: 100%;">
            <h3 style="color: #7B1FA2;">📍 Hospital Finder</h3>
            <p>Locate trusted nearby hospitals and clinics instantly. Get detailed addresses, maps integration, 
            and navigate directly from the app.</p>
            <ul style="text-align: left; padding-left: 20px;">
                <li>City-based hospital search</li>
                <li>Complete address information</li>
                <li>Direct Google Maps navigation</li>
            </ul>
        </div>
        """, unsafe_allow_html=True)
    
    with col3:
        st.markdown("""
        <div style="background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); padding: 25px; 
        margin-bottom: 20px;
        border-radius: 15px; box-shadow: 0 4px 6px rgba(0,0,0,0.1); height: 100%;">
            <h3 style="color: #7B1FA2;">📊 Health Reports</h3>
            <p>Download comprehensive PDF reports with disease trends, medical suggestions, and graphical insights 
            for personal health tracking.</p>
            <ul style="text-align: left; padding-left: 20px;">
                <li>Downloadable PDF reports</li>
                <li>Disease trend visualization</li>
                <li>Personalized medical advice</li>
            </ul>
        </div>
        """, unsafe_allow_html=True)
    
    st.markdown("---")
    
    st.markdown("### 🎯 How It Works")
    
    steps = [
        ("1️⃣", "Select Your Symptoms", "Choose from a comprehensive list of symptoms you're experiencing"),
        ("2️⃣", "Get AI Prediction", "Our ML model analyzes your symptoms and predicts possible diseases"),
        ("3️⃣", "Review Suggestions", "Receive detailed medical advice and care recommendations"),
        ("4️⃣", "Find Hospitals", "Locate nearby hospitals and clinics for professional consultation")
    ]
    
    for icon_emoji, title, description in steps:
        st.markdown(f"""
        <div style="display: flex; align-items: start; padding: 20px; background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); border-radius: 10px; margin-bottom: 15px;">
            <div style="font-size: 40px; margin-right: 20px;">{icon_emoji}</div>
            <div>
                <h4 style="margin: 0; color: #7B1FA2;">{title}</h4>
                <p style="margin: 5px 0 0 0; color: #fff;">{description}</p>
            </div>
        </div>
        """, unsafe_allow_html=True)
    
    st.markdown("---")
    
    st.markdown("""
    <div style="background: #FFF3E0; padding: 25px; border-radius: 10px; border-left: 5px solid #FF9800;">
        <h4 style="color: #E65100; margin-top: 0;">⚠️ Important Disclaimer</h4>
        <p style="color: #666; margin-bottom: 0;">
            This application provides preliminary health assessments based on symptom analysis and should NOT replace 
            professional medical diagnosis or treatment. Always consult with a certified healthcare professional for 
            accurate diagnosis and appropriate medical care. In case of medical emergencies, contact emergency services immediately.
        </p>
    </div>
    """, unsafe_allow_html=True)

# ----------------------------------------------------
# ----------------- PREDICTOR PAGE -------------------
# ----------------------------------------------------
elif page == "Disease Predictor":
    if st.session_state.user_id:
        st.markdown("<h2>🧬 Disease Prediction Dashboard</h2>", unsafe_allow_html=True)
        col1, col2 = st.columns(2)

        with col1:
            selected_symptoms = st.multiselect("Select your symptoms:", symptom_list)

        with col2:
            if st.button("🔮 Predict Disease"):
                if selected_symptoms:
                    prediction = simple_model(selected_symptoms)
                    st.markdown(f"<div class='result-box'><b>Predicted Disease:</b> {prediction}</div>", unsafe_allow_html=True)

                    c.execute("INSERT INTO history (user_id, symptoms, predicted_disease, date) VALUES (?, ?, ?, ?)",
                              (st.session_state.user_id, ", ".join(selected_symptoms), prediction, datetime.now().strftime("%Y-%m-%d %H:%M:%S")))
                    conn.commit()

                    # Display medicare suggestions based on predicted disease
                    st.markdown("### 💊 Medicare Suggestions", unsafe_allow_html=True)
                    
                    medicare_suggestions = {
                        "Malaria": "• Take prescribed antimalarial medication\n• Rest in bed and stay hydrated\n• Monitor temperature regularly\n• Seek immediate medical attention if symptoms worsen",
                        "Dengue": "• Maintain adequate hydration\n• Take paracetamol for fever (avoid aspirin)\n• Rest completely\n• Monitor platelet count regularly\n• Seek emergency care if bleeding occurs",
                        "COVID-19": "• Isolate yourself immediately\n• Monitor oxygen saturation\n• Take prescribed antiviral medication\n• Rest and stay hydrated\n• Seek medical help if breathing difficulties worsen",
                        "Common Cold": "• Stay hydrated and rest well\n• Take paracetamol for fever\n• Use saline nasal drops\n• Gargle with warm salt water\n• Seek doctor if symptoms persist > 3 days",
                        "Flu": "• Rest in bed and drink plenty of fluids\n• Take antiviral medication if prescribed\n• Use humidifier for breathing\n• Take fever reducers as needed\n• Consult doctor if symptoms worsen",
                        "Typhoid": "• Take prescribed antibiotics\n• Maintain strict hygiene\n• Eat light, easily digestible food\n• Rest completely\n• Monitor for complications",
                        "Gastroenteritis": "• Stay hydrated with oral rehydration solution\n• Avoid solid foods initially\n• Take probiotics\n• Rest and avoid dairy products\n• Seek medical help if dehydration occurs",
                        "Migraine": "• Rest in a dark, quiet room\n• Apply cold compress to head\n• Take prescribed migraine medication\n• Avoid triggers like bright lights\n• Consider preventive treatment",
                        "Food Poisoning": "• Stay hydrated\n• Avoid solid foods initially\n• Take probiotics\n• Rest and monitor symptoms\n• Seek medical help if severe dehydration",
                        "Asthma": "• Use prescribed inhaler\n• Avoid triggers\n• Monitor breathing\n• Take controller medication\n• Seek emergency care if severe attack",
                        "Bronchitis": "• Rest and stay hydrated\n• Use humidifier\n• Take prescribed medication\n• Avoid smoking and irritants\n• Seek medical help if symptoms worsen",
                        "Pneumonia": "• Take prescribed antibiotics\n• Rest completely\n• Stay hydrated\n• Monitor breathing\n• Seek immediate medical attention",
                        "Chickenpox": "• Keep skin clean and dry\n• Avoid scratching\n• Take antihistamines for itching\n• Rest and stay hydrated\n• Seek medical help if complications occur",
                        "Urinary Tract Infection": "• Take prescribed antibiotics\n• Drink plenty of water\n• Avoid caffeine and alcohol\n• Maintain good hygiene\n• Seek medical help if symptoms persist",
                        "Allergic Reaction": "• Take antihistamines\n• Avoid allergen\n• Use prescribed epinephrine if severe\n• Monitor for anaphylaxis\n• Seek emergency care if severe reaction",
                        "Hypertension-related symptoms": "• Take prescribed blood pressure medication\n• Reduce sodium intake\n• Exercise regularly\n• Monitor blood pressure\n• Seek medical help if symptoms worsen"
                    }
                    
                    suggestion = medicare_suggestions.get(prediction, "• Maintain hydration\n• Take adequate rest\n• Consult a certified physician if symptoms persist\n• Follow prescribed medication regimen\n• Monitor symptoms regularly")
                    
                    st.markdown(f"<div class='medicare-box'>{suggestion}</div>", unsafe_allow_html=True)
                    
                    if prediction in ["Malaria", "Dengue", "COVID-19", "Pneumonia", "Typhoid"]:
                        st.markdown("<p class='warn'>⚠️ Serious condition detected. Consult a doctor immediately.</p>", unsafe_allow_html=True)
                else:
                    st.warning("Please select at least one symptom.")

        # --- User History & Graphs ---
        st.markdown("<h3>Your Prediction History</h3>", unsafe_allow_html=True)
        history_df = pd.read_sql_query(f"SELECT * FROM history WHERE user_id={st.session_state.user_id}", conn)
        if not history_df.empty:
            st.dataframe(history_df[['symptoms', 'predicted_disease', 'date']])
            counts = history_df['predicted_disease'].value_counts()

            col3, col4 = st.columns(2)
            with col3:
                fig, ax = plt.subplots(figsize=(4, 3))
                ax.plot(counts.index, counts.values, color='black', marker='o')
                ax.set_title("Disease Trends")
                st.pyplot(fig)
            with col4:
                fig2, ax2 = plt.subplots(figsize=(4, 3))
                ax2.bar(counts.index, counts.values, color='#4CAF50')
                ax2.set_title("Disease Frequency")
                st.pyplot(fig2)
                
            # Add medicare suggestions for the most recent prediction
            if not history_df.empty:
                latest_prediction = history_df.iloc[-1]['predicted_disease']
                st.markdown(f"### 💊 Latest Prediction Medicare Suggestions ({latest_prediction})", unsafe_allow_html=True)
                
                medicare_suggestions = {
                    "Malaria": "• Take prescribed antimalarial medication\n• Rest in bed and stay hydrated\n• Monitor temperature regularly\n• Seek immediate medical attention if symptoms worsen",
                    "Dengue": "• Maintain adequate hydration\n• Take paracetamol for fever (avoid aspirin)\n• Rest completely\n• Monitor platelet count regularly\n• Seek emergency care if bleeding occurs",
                    "COVID-19": "• Isolate yourself immediately\n• Monitor oxygen saturation\n• Take prescribed antiviral medication\n• Rest and stay hydrated\n• Seek medical help if breathing difficulties worsen",
                    "Common Cold": "• Stay hydrated and rest well\n• Take paracetamol for fever\n• Use saline nasal drops\n• Gargle with warm salt water\n• Seek doctor if symptoms persist > 3 days",
                    "Flu": "• Rest in bed and drink plenty of fluids\n• Take antiviral medication if prescribed\n• Use humidifier for breathing\n• Take fever reducers as needed\n• Consult doctor if symptoms worsen",
                    "Typhoid": "• Take prescribed antibiotics\n• Maintain strict hygiene\n• Eat light, easily digestible food\n• Rest completely\n• Monitor for complications",
                    "Gastroenteritis": "• Stay hydrated with oral rehydration solution\n• Avoid solid foods initially\n• Take probiotics\n• Rest and avoid dairy products\n• Seek medical help if dehydration occurs",
                    "Migraine": "• Rest in a dark, quiet room\n• Apply cold compress to head\n• Take prescribed migraine medication\n• Avoid triggers like bright lights\n• Consider preventive treatment",
                    "Food Poisoning": "• Stay hydrated\n• Avoid solid foods initially\n• Take probiotics\n• Rest and monitor symptoms\n• Seek medical help if severe dehydration",
                    "Asthma": "• Use prescribed inhaler\n• Avoid triggers\n• Monitor breathing\n• Take controller medication\n• Seek emergency care if severe attack",
                    "Bronchitis": "• Rest and stay hydrated\n• Use humidifier\n• Take prescribed medication\n• Avoid smoking and irritants\n• Seek medical help if symptoms worsen",
                    "Pneumonia": "• Take prescribed antibiotics\n• Rest completely\n• Stay hydrated\n• Monitor breathing\n• Seek immediate medical attention",
                    "Chickenpox": "• Keep skin clean and dry\n• Avoid scratching\n• Take antihistamines for itching\n• Rest and stay hydrated\n• Seek medical help if complications occur",
                    "Urinary Tract Infection": "• Take prescribed antibiotics\n• Drink plenty of water\n• Avoid caffeine and alcohol\n• Maintain good hygiene\n• Seek medical help if symptoms persist",
                    "Allergic Reaction": "• Take antihistamines\n• Avoid allergen\n• Use prescribed epinephrine if severe\n• Monitor for anaphylaxis\n• Seek emergency care if severe reaction",
                    "Hypertension-related symptoms": "• Take prescribed blood pressure medication\n• Reduce sodium intake\n• Exercise regularly\n• Monitor blood pressure\n• Seek medical help if symptoms worsen"
                }
                
                suggestion = medicare_suggestions.get(latest_prediction, "• Maintain hydration\n• Take adequate rest\n• Consult a certified physician if symptoms persist\n• Follow prescribed medication regimen\n• Monitor symptoms regularly")
                
                st.markdown(f"<div class='medicare-box'>{suggestion}</div>", unsafe_allow_html=True)
        else:
            st.info("No predictions found yet.")

    else:
        st.warning("Please login to access predictions.")

# ----------------------------------------------------
# ----------------- HOSPITAL PAGE --------------------
# ----------------------------------------------------
elif page == "Nearby Hospitals":
    st.markdown("<h2>🏥 Find Nearby Hospitals</h2>", unsafe_allow_html=True)
    city = st.text_input("Enter your city:", placeholder="Type your city name here...")
    
    if city:
        try:
            # Use Nominatim API for better city search
            api_url = f"https://nominatim.openstreetmap.org/search?q={city}&format=json&limit=1&addressdetails=1"
            headers = {'User-Agent': 'AI Disease Predictor App'}
            response = requests.get(api_url, headers=headers)
            
            if response.status_code == 200:
                data = response.json()
                if data:
                    lat, lon = float(data[0]["lat"]), float(data[0]["lon"])
                    display_name = data[0].get("display_name", city)
                    
                    # Create a map with the city location
                    map_data = pd.DataFrame({
                        'lat': [lat], 
                        'lon': [lon],
                        'name': [f"Hospitals near {city}"]
                    })
                    st.map(map_data)
                    st.success(f"Showing location for {display_name}")
                    
                    # Provide additional hospital search options
                    st.markdown("### 🏥 Hospital Search Options")
                    st.markdown(f"""
                    **For more detailed hospital listings, try these options:**
                    
                    1. **Google Maps**: Search for "hospitals near {city}"
                    2. **Local Directory**: Check your local phone directory
                    3. **Emergency Services**: Call 108 (India) or your local emergency number
                    4. **Online Directories**: Use hospital finder websites
                    """)
                    
                    # Get hospitals for the city
                    hospitals_list = get_hospitals_for_city(city)
                    
                    if hospitals_list:
                        st.markdown(f"### 🏥 Major Hospitals in {city.title()}")
                        st.markdown("---")
                        
                        for idx, (hospital_name, address) in enumerate(hospitals_list, 1):
                            # Create Google Maps link
                            maps_link = f"https://www.google.com/maps/search/{hospital_name.replace(' ', '+')}+{city.replace(' ', '+')}"
                            
                            st.markdown(f"""
                            <div style="background: linear-gradient(135deg, #E1BEE7 0%, #F3E5F5 100%); padding: 20px; border-radius: 10px; border-left: 5px solid #7B1FA2; margin-bottom: 15px;">
                                <div style="display: flex; justify-content: space-between; align-items: start;">
                                    <div style="flex: 1;">
                                        <h4 style="color: #7B1FA2; margin: 0 0 10px 0; font-size: 20px;">{idx}. {hospital_name}</h4>
                                        <p style="color: #666; margin: 0 0 10px 0; font-size: 14px;">📍 {address}</p>
                                        <a href="{maps_link}" target="_blank" style="background: #7B1FA2; color: white; padding: 8px 16px; border-radius: 5px; text-decoration: none; display: inline-block; font-weight: 600;">
                                            🗺️ Open in Google Maps
                                        </a>
                                    </div>
                                </div>
                            </div>
                            """, unsafe_allow_html=True)
                else:
                    st.warning(f"No results found for '{city}'. Please check the spelling or try a nearby major city.")
            else:
                st.error("Unable to connect to location services. Please try again later.")
        except Exception as e:
            st.error(f"Error searching for hospitals: {str(e)}")
            st.info("Please try again with a different city name.")
    else:
        st.info("Start typing your city name to see nearby hospitals.")

# ----------------------------------------------------
# ------------------- REPORTS PAGE -------------------
# ----------------------------------------------------
elif page == "Reports":
    st.markdown("<h2>📄 Generate Health Report</h2>", unsafe_allow_html=True)
    if st.session_state.user_id:
        data = pd.read_sql_query(f"SELECT * FROM history WHERE user_id={st.session_state.user_id}", conn)
        if not data.empty and st.button("Generate PDF Report"):
            pdf = FPDF()
            pdf.add_page()
            pdf.set_font("Arial", "B", 16)
            pdf.cell(200, 10, "AI Disease Prediction Report", ln=True, align="C")
            pdf.set_font("Arial", size=12)
            pdf.cell(200, 10, f"User: {st.session_state.username}", ln=True)
            pdf.ln(10)

            # Table
            pdf.set_font("Arial", "B", 12)
            pdf.cell(0, 10, "Prediction History:", ln=True)
            pdf.set_font("Arial", "", 10)
            for _, row in data.iterrows():
                pdf.multi_cell(0, 6, f"Date: {row['date']}", border=0)
                pdf.multi_cell(0, 6, f"Disease: {row['predicted_disease']}", border=0)
                pdf.multi_cell(0, 6, f"Symptoms: {row['symptoms']}", border=0)
                pdf.ln(3)

            pdf.ln(5)
            pdf.set_font("Arial", "B", 12)
            pdf.cell(0, 10, "Medical Suggestions:", ln=True)
            pdf.set_font("Arial", "", 11)
            
            # Add specific medicare suggestions for each disease
            medicare_suggestions = {
                "Malaria": "• Take prescribed antimalarial medication\n• Rest in bed and stay hydrated\n• Monitor temperature regularly\n• Seek immediate medical attention if symptoms worsen",
                "Dengue": "• Maintain adequate hydration\n• Take paracetamol for fever (avoid aspirin)\n• Rest completely\n• Monitor platelet count regularly\n• Seek emergency care if bleeding occurs",
                "COVID-19": "• Isolate yourself immediately\n• Monitor oxygen saturation\n• Take prescribed antiviral medication\n• Rest and stay hydrated\n• Seek medical help if breathing difficulties worsen",
                "Common Cold": "• Stay hydrated and rest well\n• Take paracetamol for fever\n• Use saline nasal drops\n• Gargle with warm salt water\n• Seek doctor if symptoms persist > 3 days",
                "Flu": "• Rest in bed and drink plenty of fluids\n• Take antiviral medication if prescribed\n• Use humidifier for breathing\n• Take fever reducers as needed\n• Consult doctor if symptoms worsen",
                "Typhoid": "• Take prescribed antibiotics\n• Maintain strict hygiene\n• Eat light, easily digestible food\n• Rest completely\n• Monitor for complications",
                "Gastroenteritis": "• Stay hydrated with oral rehydration solution\n• Avoid solid foods initially\n• Take probiotics\n• Rest and avoid dairy products\n• Seek medical help if dehydration occurs",
                "Migraine": "• Rest in a dark, quiet room\n• Apply cold compress to head\n• Take prescribed migraine medication\n• Avoid triggers like bright lights\n• Consider preventive treatment",
                "Food Poisoning": "• Stay hydrated\n• Avoid solid foods initially\n• Take probiotics\n• Rest and monitor symptoms\n• Seek medical help if severe dehydration",
                "Asthma": "• Use prescribed inhaler\n• Avoid triggers\n• Monitor breathing\n• Take controller medication\n• Seek emergency care if severe attack",
                "Bronchitis": "• Rest and stay hydrated\n• Use humidifier\n• Take prescribed medication\n• Avoid smoking and irritants\n• Seek medical help if symptoms worsen",
                "Pneumonia": "• Take prescribed antibiotics\n• Rest completely\n• Stay hydrated\n• Monitor breathing\n• Seek immediate medical attention",
                "Chickenpox": "• Keep skin clean and dry\n• Avoid scratching\n• Take antihistamines for itching\n• Rest and stay hydrated\n• Seek medical help if complications occur",
                "Urinary Tract Infection": "• Take prescribed antibiotics\n• Drink plenty of water\n• Avoid caffeine and alcohol\n• Maintain good hygiene\n• Seek medical help if symptoms persist",
                "Allergic Reaction": "• Take antihistamines\n• Avoid allergen\n• Use prescribed epinephrine if severe\n• Monitor for anaphylaxis\n• Seek emergency care if severe reaction",
                "Hypertension-related symptoms": "• Take prescribed blood pressure medication\n• Reduce sodium intake\n• Exercise regularly\n• Monitor blood pressure\n• Seek medical help if symptoms worsen"
            }
            
            # Get unique diseases from the data
            unique_diseases = data['predicted_disease'].unique()
            for disease in unique_diseases:
                pdf.set_font("Arial", "B", 11)
                pdf.cell(0, 8, f"For {disease}:", ln=True)
                pdf.set_font("Arial", "", 10)
                suggestion = medicare_suggestions.get(disease, "• Maintain hydration\n• Take adequate rest\n• Consult a certified physician if symptoms persist\n• Follow prescribed medication regimen\n• Monitor symptoms regularly")
                pdf.multi_cell(0, 6, suggestion, border=0)
                pdf.ln(2)

            pdf_bytes = pdf.output(dest="S").encode("latin1")
            st.download_button("⬇️ Download Detailed Report", data=pdf_bytes, file_name="Health_Report.pdf", mime="application/pdf")
        else:
            st.info("No prediction data available.")
    else:
        st.warning("Login required to generate report.")

# ----------------------------------------------------
# ------------------- ABOUT US -----------------------
# ----------------------------------------------------
elif page == "About Us":
    st.markdown("# 📖 About Us")
    st.markdown("""
    <div style="background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); padding: 30px; border-radius: 15px; color: white; margin-bottom: 20px;">
        <h2 style="color: white; margin: 0;">Welcome to AI Disease Predictor</h2>
        <p style="color: #f0f0f0; font-size: 16px; margin: 10px 0 0 0;">
            A comprehensive smart healthcare assistant that leverages cutting-edge Artificial Intelligence 
            and Machine Learning algorithms to analyze symptoms and predict potential diseases. Our platform aims to provide early 
            diagnosis assistance, helping users make informed decisions about their health.
        </p>
    </div>
    """, unsafe_allow_html=True)
    
    st.markdown("---")
    
    st.markdown("""
    <div style="background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); padding: 25px; border-radius: 10px; border-left: 5px solid #4A148C;">
        <h3>🎯 Our Mission</h3>
        <p style="font-size: 16px;">
            To democratize early diagnosis and make healthcare accessible to everyone by providing AI-driven medical insights, 
            hospital recommendations, and comprehensive health reports - all at your fingertips.
        </p>
    </div>
    """, unsafe_allow_html=True)
    
    st.markdown("### 🌟 Key Features")
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.info("""
        **🤖 AI-Powered Predictions**
        
        Advanced ML models trained 
        
        Real-time disease predictions
        
        Symptom-based analysis
        """)
    
    with col2:
        st.info("""
        **🏥 Hospital Finder**
        
        Find nearby hospitals instantly
        
        Detailed address information
        
        Map navigation support
        """)
    
    with col3:
        st.info("""
        **📊 Health Reports**
        
        Downloadable PDF reports
        
        Disease trends visualization
        
        Medical suggestions included
        """)
    
    st.markdown("---")
    
    st.markdown("### 💬 Testimonials")
    st.markdown("<p style='color: #666;'>Here's what our users have to say:</p>", unsafe_allow_html=True)
    st.markdown("""
    <div style="display: flex; gap: 15px; overflow-x: auto; padding: 10px 0;">
        <div style="background: #E1BEE7; padding: 20px; border-radius: 10px; min-width: 250px; border-left: 4px solid #7B1FA2;">
            <p style="font-weight: bold; margin-bottom: 5px;">⭐ John D.</p>
            <p style="margin: 0;">"This app helped me get early treatment. The predictions are spot on!"</p>
        </div>
        <div style="background: #E1BEE7; padding: 20px; border-radius: 10px; min-width: 250px; border-left: 4px solid #7B1FA2;">
            <p style="font-weight: bold; margin-bottom: 5px;">⭐ Priya S.</p>
            <p style="margin: 0;">"The best part is the PDF report and hospital suggestions. Very helpful!"</p>
        </div>
        <div style="background: #E1BEE7; padding: 20px; border-radius: 10px; min-width: 250px; border-left: 4px solid #7B1FA2;">
            <p style="font-weight: bold; margin-bottom: 5px;">⭐ David R.</p>
            <p style="margin: 0;">"User-friendly, accurate, and genuinely useful for health tracking."</p>
        </div>
        <div style="background: #E1BEE7; padding: 20px; border-radius: 10px; min-width: 250px; border-left: 4px solid #7B1FA2;">
            <p style="font-weight: bold; margin-bottom: 5px;">⭐ Sarah M.</p>
            <p style="margin: 0;">"Great tool for preliminary health assessment. Doctor recommended!"</p>
        </div>
        <div style="background: #E1BEE7; padding: 20px; border-radius: 10px; min-width: 250px; border-left: 4px solid #7B1FA2;">
            <p style="font-weight: bold; margin-bottom: 5px;">⭐ Raj K.</p>
            <p style="margin: 0;">"Saves time and provides valuable insights. Highly recommended!"</p>
        </div>
    </div>
    """, unsafe_allow_html=True)
    
    st.markdown("---")
    
    
    
    st.markdown("### 📞 Contact & Support")
    
    # Display contact cards in columns
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.info("""
        **📧 Email Support**
        
        support@aidiseasepredictor.com
        
        Email us for technical support or inquiries
        """)
    
    with col2:
        st.info("""
        **📞 Phone Support**
        
        +1 (555) 123-4567
        
        Available: Mon-Fri, 9 AM - 6 PM EST
        """)
    
    with col3:
        st.info("""
        **🆘 Emergency**
        
        108 (India)
        
        For medical emergencies, contact emergency services immediately
        """)
    
    st.markdown("---")
    
    st.markdown("#### 🏥 Business Hours")
    st.markdown("""
    - **Monday - Friday:** 9:00 AM - 6:00 PM
    - **Saturday:** 10:00 AM - 4:00 PM  
    - **Sunday:** Closed
    """)
    
    st.markdown("---")
    
    st.warning("""
    **⚠️ Important Notice**
    
    This application is for preliminary assessment only and should not replace professional medical advice. 
    Always consult with a certified healthcare professional for proper diagnosis and treatment.
    """)

# ----------------------------------------------------
# ----------------- LOGIN / SIGNUP -------------------
# ----------------------------------------------------
# ----------------- LOGIN / SIGNUP -------------------
elif page == "Login / Signup":
    st.markdown("<h2>🔐 User Authentication</h2>", unsafe_allow_html=True)
    choice = st.radio("Choose:", ["Login", "Signup"])
    username = st.text_input("Username")
    password = st.text_input("Password", type="password")

    if choice == "Signup":
        if st.button("Create Account"):
            uid = signup(username, password)
            if uid:
                st.success("Account created. Please login.")
            else:
                st.error("Username already exists.")
    else:
        # This is the LOGIN branch — ensure all lines below are indented under the else
        if st.button("Login"):
            uid = login(username, password)
            if uid:
                st.session_state.user_id = uid
                st.session_state.username = username
                st.session_state.active_page = "Disease Predictor"
                st.success(f"Welcome {username}!")
                st.rerun()
            else:
                st.error("Invalid credentials.")


