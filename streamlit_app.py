import streamlit as st

st.title("Tugas Project DKK")
st.header("Luas Segitiga")
st.markdown(
    """ 
    Farah Nur Halizah (14) kelas X TJKT 1
    """
)

a = st.number_input("Masukkan alas")
t = st.number_input("Masukkan tinggi")

if st.button("Hitung", type="secondary"):
    h = 1/2 * a * t
    
    st.markdown("Hasilnya adalah")
    st.subheader(h)
