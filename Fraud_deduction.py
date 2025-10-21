import streamlit as st
import pandas as pd
import joblib


model = joblib.load("fraud_detection_model.pkl")


st.set_page_config(page_title="Fraud Detection App", layout="wide")

st.markdown("""
    <style>
        .main {
            background-color: #0e1117;
            color: white;
        }
        h1, h4 {
            color: white;
        }
        .css-1d391kg {
            background-color: #262730;
        }
    </style>
""", unsafe_allow_html=True)


st.title("Fraud Detection App")
st.markdown("<h4 style='color: #4CAF50;'>Détectez si une transaction est frauduleuse</h4>", unsafe_allow_html=True)

transaction_mapping = {
    "Cash out": "CASH_OUT",
    "Payment": "PAYMENT",
    "Transfer": "TRANSFER",
    "Debit": "DEBIT",
    "Credit": "PAYMENT"
}
known_types = ["CASH_OUT", "PAYMENT", "TRANSFER", "DEBIT"]

if "transactions" not in st.session_state:
    st.session_state.transactions = pd.DataFrame(columns=[
        "type", "amount", "oldbalanceOrg", "newbalanceOrig", "oldbalanceDest", "newbalanceDest"
    ])

mode = st.radio("Choisissez la méthode :", ["Saisie manuelle", "Upload CSV"])

if mode == "Saisie manuelle":
    with st.sidebar:
        st.header("Paramètres de la transaction")
        transaction_type = st.selectbox("Transaction Type", list(transaction_mapping.keys()))
        amount = st.number_input("💰 Transaction Amount", min_value=0.0, value=1000.0)
        oldbalance_org = st.number_input("🏦 Old Balance Origin", min_value=0.0, value=10000.0)
        newbalance_org = st.number_input("🏦 New Balance Origin", min_value=0.0, value=9000.0)
        oldbalance_dest = st.number_input("🏦 Old Balance Destination", min_value=0.0, value=0.0)
        newbalance_dest = st.number_input("🏦 New Balance Destination", min_value=0.0, value=0.0)

        if st.button("➕ Ajouter au tableau"):
            mapped_type = transaction_mapping[transaction_type]
            new_row = pd.DataFrame([{
                "type": mapped_type,
                "amount": amount,
                "oldbalanceOrg": oldbalance_org,
                "newbalanceOrig": newbalance_org,
                "oldbalanceDest": oldbalance_dest,
                "newbalanceDest": newbalance_dest
            }])
            st.session_state.transactions = pd.concat([st.session_state.transactions, new_row], ignore_index=True)
            st.success("✅ Transaction ajoutée")

elif mode == "Upload CSV":
    uploaded_file = st.file_uploader("📂 Importer un fichier CSV :", type=["csv"])
    if uploaded_file is not None:
        try:
            data = pd.read_csv(uploaded_file)
            required_cols = ["type", "amount", "oldbalanceOrg", "newbalanceOrig", "oldbalanceDest", "newbalanceDest"]

            if all(col in data.columns for col in required_cols):
                data["type"] = data["type"].map(lambda x: transaction_mapping.get(x, x))
                data = data[data["type"].isin(known_types)]

                if len(data) > 0:
                    st.session_state.transactions = pd.concat([st.session_state.transactions, data], ignore_index=True)
                    st.success("✅ Transactions importées depuis le CSV")
                else:
                    st.error("⚠️ Aucune transaction valide trouvée")
            else:
                st.error(f"⚠️ Le fichier doit contenir les colonnes : {required_cols}")
        except Exception as e:
            st.error(f"Erreur : {e}")


st.subheader("📊 Données saisies")
st.dataframe(st.session_state.transactions, use_container_width=True)

if not st.session_state.transactions.empty:
    if st.button("🚀 Lancer la détection"):
        try:
            predictions = model.predict(st.session_state.transactions)
            st.session_state.transactions["Prédiction"] = ["⚠️ Frauduleuse" if p == 1 else "✅ Légitime" for p in predictions]
            st.success("✅ Prédictions terminées")
            st.dataframe(st.session_state.transactions, use_container_width=True)
        except Exception as e:
            st.error(f"Erreur : {e}")

if st.button("🗑️ Réinitialiser le tableau"):
    st.session_state.transactions = pd.DataFrame(columns=st.session_state.transactions.columns)
    st.warning("Tableau réinitialisé")
