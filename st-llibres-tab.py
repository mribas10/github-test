import streamlit as st
import sqlite3
import carregar

@st.fragment(run_every="2m")
def actualitzar_dades():
    dades = carregar.carrega()
    st.session_state["dades"] = dades
    if len(dades) > 0:
        st.metric (label= dades[0], value=int(dades[1]))
    else :
        st.text(dades)
    

# Inici del programa

conn = sqlite3.connect('./dat/llibres.db')
cursor = conn.cursor()

st.title("📚 Gestor de llibres amb SQLite")
actualitzar_dades()

# Pestanyes principals
tabs = st.tabs(["📖 Llibres", "🧑‍💼 Autors", "🏢 Editorials"])

# 📖 Pestanya Llibres
with tabs[0]:
    st.subheader("Llista de llibres")
    cursor.execute('''
        SELECT llibres.id_llibre, llibres.titol, llibres.any_publicacio,
               autors.nom || ' ' || autors.cognoms AS autor,
               editorials.nom AS editorial
        FROM llibres
        JOIN autors ON llibres.id_autor = autors.id_autor
        JOIN editorials ON llibres.id_editorial = editorials.id_editorial
    ''')
    llibres = cursor.fetchall()
    for llibre in llibres:
        st.write(f"📘 {llibre[1]} ({llibre[2]}) - {llibre[3]} / {llibre[4]}")

    st.subheader("Afegir llibre")
    titol = st.text_input("Títol")
    any_publicacio = st.number_input("Any de publicació", min_value=1000, max_value=2100)

    cursor.execute("SELECT id_autor, nom || ' ' || cognoms FROM autors")
    autors = cursor.fetchall()
    if autors != None:
        autor_id = st.selectbox("Autor", autors, format_func=lambda x: x[1])

    cursor.execute("SELECT id_editorial, nom FROM editorials")
    editorials = cursor.fetchall()
    if editorials != None:
        editorial_id = st.selectbox("Editorial", editorials, format_func=lambda x: x[1])

    if st.button("Afegir llibre"):
        cursor.execute("INSERT INTO llibres (titol, any_publicacio, id_autor, id_editorial) VALUES (?, ?, ?, ?)",
                       (titol, any_publicacio, autor_id[0], editorial_id[0]))
        conn.commit()
        st.success("Llibre afegit!")

    st.subheader("Editar o eliminar llibre")
    if len(llibres) > 0 :
        llibre_sel = st.selectbox("Selecciona un llibre", llibres, format_func=lambda x: x[1])
        nou_titol = st.text_input("Nou títol", value=llibre_sel[1])
        nou_any = st.number_input("Nou any", value=llibre_sel[2])

        if st.button("Actualitzar llibre"):
            cursor.execute("UPDATE llibres SET titol = ?, any_publicacio = ? WHERE id_llibre = ?",
                           (nou_titol, nou_any, llibre_sel[0]))
            conn.commit()
            st.success("Llibre actualitzat!")

        if st.button("Eliminar llibre"):
            cursor.execute("DELETE FROM llibres WHERE id_llibre = ?", (llibre_sel[0],))
            conn.commit()
            st.warning("Llibre eliminat.")

# 🧑‍💼 Pestanya Autors
with tabs[1]:
    st.subheader("Afegir autor")
    nom_autor = st.text_input("Nom")
    cognoms_autor = st.text_input("Cognoms")
    pais_autor = st.text_input("País Autor")

    if st.button("Afegir autor"):
        cursor.execute("INSERT INTO autors (nom, cognoms, pais) VALUES (?, ?, ?)",
                       (nom_autor, cognoms_autor, pais_autor))
        conn.commit()
        st.success("Autor afegit!")

# 🏢 Pestanya Editorials
with tabs[2]:
    st.subheader("Afegir editorial")
    nom_editorial = st.text_input("Nom editorial")
    pais_editorial = st.text_input("País Ed")

    if st.button("Afegir editorial"):
        cursor.execute("INSERT INTO editorials (nom, pais) VALUES (?, ?)",
                       (nom_editorial, pais_editorial))
        conn.commit()
        st.success("Editorial afegida!")

conn.close()
