import streamlit as st
import yfinance as yf
import pandas as pd

# Configuración del título de la web
st.title("👁️ Rastreador de Movimientos de CEOs y Altos Mandos")
st.write("Analiza las transacciones de insiders para detectar anomalías antes que el mercado.")

# Caja de texto para que el usuario ponga la empresa
ticker = st.text_input("Ingresa el Ticker de la empresa (Ej: NVDA, AAPL, MSFT, TSLA):", "NVDA").upper()

if ticker:
    st.subheader(f"Últimos movimientos reportados para: {ticker}")
    
    with st.spinner("Buscando datos en la SEC y Yahoo Finance..."):
        try:
            empresa = yf.Ticker(ticker)
            df = empresa.insider_transactions
            
            if df is not None and not df.empty:
                # Limpieza de columnas para mostrar en la web
                columnas_interes = ['Shares', 'Value', 'Text', 'Insider', 'Position']
                columnas_validas = [c for c in columnas_interes if c in df.columns]
                
                df_mostrar = df[columnas_validas]
                
                # Mostramos los datos en una tabla interactiva de Streamlit
                st.dataframe(df_mostrar, use_container_width=True)
                
                # Alerta inteligente si detectamos compras grandes
                compras = df_mostrar[df_mostrar['Text'].str.contains('Buy|Purchase', case=False, na=False)]
                if not compras.empty:
                    st.success(f"🔥 ¡Atención! Se detectaron {len(compras)} transacciones de COMPRA por parte de directivos recientemente.")
                else:
                    st.info("Los movimientos recientes parecen ser ventas automáticas, opciones o compensaciones programadas.")
                    
            else:
                st.warning("No se encontraron transacciones recientes de insiders para este ticker.")
                
        except Exception as e:
            st.error(f"No pudimos procesar el ticker. Asegúrate de que esté bien escrito. Error: {e}")