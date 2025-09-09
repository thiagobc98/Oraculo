import os
from time import sleep
import streamlit as st
from langchain_community.document_loaders import (
    WebBaseLoader,
    YoutubeLoader,
    CSVLoader,
    PyPDFLoader,
    TextLoader
)
from fake_useragent import UserAgent

def carrega_site(url):
    if not url:
        st.error("⚠️ URL vazia")
        st.stop()
    documento = ''
    for i in range(5):
        try:
            os.environ['USER_AGENT'] = UserAgent().random
            loader = WebBaseLoader(url, raise_for_status=True)
            lista_documentos = loader.load()
            documento = '\n\n'.join([doc.page_content for doc in lista_documentos])
            break
        except Exception as e:
            print(f'Erro ao carregar o site (tentativa {i+1}): {e}')
            sleep(3)
    if documento == '':
        st.error('Não foi possível carregar o site')
        st.stop()
    return documento

def carrega_youtube(video_id):
    if not video_id:
        st.error("⚠️ URL do vídeo vazia")
        st.stop()
    try:
        loader = YoutubeLoader(video_id, add_video_info=False, language=['pt'])
        lista_documentos = loader.load()
        documento = '\n\n'.join([doc.page_content for doc in lista_documentos])
        return documento
    except Exception as e:
        st.error(f"Erro ao carregar o vídeo: {e}")
        st.stop()

def carrega_csv(caminho):
    if not caminho or not os.path.exists(caminho):
        st.error("⚠️ Arquivo CSV inválido")
        st.stop()
    try:
        loader = CSVLoader(caminho)
        lista_documentos = loader.load()
        documento = '\n\n'.join([doc.page_content for doc in lista_documentos])
        return documento
    except Exception as e:
        st.error(f"Erro ao carregar CSV: {e}")
        st.stop()

def carrega_pdf(caminho):
    if not caminho or not os.path.exists(caminho):
        st.error("⚠️ Arquivo PDF inválido")
        st.stop()
    try:
        loader = PyPDFLoader(caminho)
        lista_documentos = loader.load()
        documento = '\n\n'.join([doc.page_content for doc in lista_documentos])
        return documento
    except Exception as e:
        st.error(f"Erro ao carregar PDF: {e}")
        st.stop()

def carrega_txt(caminho):
    if not caminho or not os.path.exists(caminho):
        st.error("⚠️ Arquivo TXT inválido")
        st.stop()
    try:
        loader = TextLoader(caminho)
        lista_documentos = loader.load()
        documento = '\n\n'.join([doc.page_content for doc in lista_documentos])
        return documento
    except Exception as e:
        st.error(f"Erro ao carregar TXT: {e}")
        st.stop()
