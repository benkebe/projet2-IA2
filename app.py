import streamlit as st
from cbir import search, distance_functions
from PIL import Image
import os

st.set_page_config(page_title="CBIR Intelligent", layout="wide")

st.title("Application Web pour la recherche d’image : CBIR")
st.markdown("---")
uploaded_file = st.file_uploader("Televerser une image", type=["jpg", "png", "jpeg"])


with st.sidebar:
    st.title("Projet2 IA2")
    st.header("MENU")

        
    k = st.slider("Nombre de resultats", min_value=1, max_value=20, value=5)
    
    distance_name = st.selectbox(
        "Mesure de distance",
        options=list(distance_functions.keys()),
        index=0
    )
    
    descriptor_name = st.selectbox(
        "Descripteur",
        options=["GLCM", "Haralick", "BitDesc", "Concaténation"],
        index=3
    )
    


if uploaded_file is not None:
    temp_path = "temp_query.jpg"
    with open(temp_path, "wb") as f:
        f.write(uploaded_file.getbuffer())
    
    col1, col2 = st.columns([1, 2])
    
    with col1:
        st.subheader("Image requete")
        st.image(uploaded_file, use_container_width=True)
    
    with col2:
        st.subheader("Recherche en cours")
        
        with st.spinner("Analyse de l'image et recherche des similaires..."):
            results = search(temp_path, k, distance_name, descriptor_name)
        
        if results:
            st.success(f"{len(results)} images similaires trouvees")
            
            st.subheader("Resultats de la recherche :")
            
            cols = st.columns(min(4, k))
            for idx, (img_path, distance) in enumerate(results):
                col_idx = idx % len(cols)
                with cols[col_idx]:
                    try:
                        img = Image.open(img_path)
                        st.image(img, use_container_width=True)
                        st.caption(f"Distance {distance_name}: {distance:.4f}")
                        st.caption(f"Fichier: {os.path.basename(img_path)}")
                    except:
                        st.error("Erreur chargement image")
        else:
            st.error("Aucun resultat trouve")
    
    if os.path.exists(temp_path):
        os.remove(temp_path)

else:
    st.info("Televersez une image pour commencer la recherche")
    
    