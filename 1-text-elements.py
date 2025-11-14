#import libray yang dibutuhkan
import streamlit as st

#Bagian 1: text element
# header - untuk membuat tulisan header
st.header("Ini header")
st.subheader("ini sub header")
st.text("ini text biasa tanpa format")
st.markdown("**ini teks bold** dan *ini teks italic*")
st.markdown("""
- Ini baris 1
- Ini baris 2
""")
st.caption("ini caption")
st.title("ini judul")

#TUGAS
#1. Tuliskan judul praktikum pakai title()
st.title("Praktikum 1 Visualisasi Data")

st.subheader("Bagian 1: Teks Element")

st.markdown("""
- Taufik Hidayat - 0110222093
-            
""")

#Bagian 2: Menampilkan rumus(Latex)
st.header("Displaying LaTeX")
st.latex(r''' \cos^2\theta = 1-2\sin^2\theta ''') #rumus trigonometri
st.latex(r''' (a+b)^2 = a^2 + b^2 + 2ab ''') #rumus kuadrat binominal

#Bagian 3: Menampilkan kode program
st.header("Displaying Code")
st.subheader("Python Code")

#simpan ke variabel
code = '''
def hello():
    print("Hello, Streamlit!)
'''

#st.code() untuk menampilkan potongan kode dengan format rapi dan syntax highlighting
st.code(code, language='python')

st.subheader("Java Code")
st.code("""
public class CFG{
          public static void main(String arg[]) {
              System.out.printIn("Hello World!);
          }
}
""", language='java')
# Fungsi st.code() bisa digunakan untuk bahasa pemrograman lain seperti Java, JavaScript, C++, HTML, dll

st.subheader("Javascript Code")
st.code("""
<script>
try {
    addalert("Welcome guest!); // kesalahan ketik (addalert)
    sengaja dibuat untuk menimbulkan error
}  
catch(err) {
    document.getElementById("demo").InnerHTML = err.massage; //
    menampilkan pesan error di elemen HTML dengan id 'demo'
}
</script>
""", language='javascript')
# Kode ini menunjukkan contoh bagaimana menangani error (exception) di Javascript
# Hasilnya tidak dijalankan di JavaScript, tapi ditampilkan sebagai contoh kode