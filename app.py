import streamlit as st
import os

# --- 1. 引入 Ollama 與基礎套件 ---
try:
    from langchain_community.chat_models import ChatOllama
    from langchain_community.embeddings import OllamaEmbeddings
    from langchain_community.vectorstores import FAISS
    from langchain_text_splitters import RecursiveCharacterTextSplitter
    from langchain_core.documents import Document
    from langchain_core.prompts import ChatPromptTemplate
except ImportError as e:
    st.error(f"環境錯誤: 缺少必要套件。請確認已安裝 langchain-community 與 faiss-cpu。\n錯誤訊息: {e}")
    st.stop()

# 設定頁面
st.set_page_config(page_title="Archie's Local RAG (Ollama)", layout="wide")

class ManualOllamaEngine:
    """
    手動版 Ollama RAG 引擎。
    完全本機執行，不依賴外部 API，且繞過 LangChain Chain 的複雜依賴。
    """
    def __init__(self):
        print("🔧 初始化 Ollama 引擎...")
        
        # 1. 初始化 Embedding
        # 優先嘗試 nomic-embed-text (專門做向量的輕量模型)，如果沒有則回退到 llama3
        try:
            self.embeddings = OllamaEmbeddings(model="nomic-embed-text")
            # 測試一下模型是否存在
            self.embeddings.embed_query("test")
        except:
            st.toast("⚠️ 檢測到未安裝 nomic-embed-text，將使用 llama3 進行向量化 (速度較慢)", icon="🐢")
            self.embeddings = OllamaEmbeddings(model="llama3")

        # 2. 初始化 LLM (Llama 3)
        self.llm = ChatOllama(
            model="llama3", 
            temperature=0
        )
        self.vector_store = None

    def ingest_text(self, text: str):
        # 1. 切分文本
        docs = [Document(page_content=text, metadata={"source": "upload"})]
        splitter = RecursiveCharacterTextSplitter(chunk_size=1000, chunk_overlap=200)
        splits = splitter.split_documents(docs)
        
        if not splits:
            raise ValueError("文本太短")

        # 2. 建立向量資料庫 (FAISS)
        self.vector_store = FAISS.from_documents(splits, self.embeddings)

    def ask(self, query: str):
        if not self.vector_store:
            return {"answer": "請先建立索引", "context": []}
        
        # --- 手動 RAG 流程 ---
        
        # 1. 檢索 (Retrieval)
        docs = self.vector_store.similarity_search(query, k=3)
        
        # 2. 整理上下文
        context_text = "\n\n".join([d.page_content for d in docs])
        
        # 3. 組合 Prompt
        # 為了讓 Llama 3 更穩定，我們使用明確的 Prompt Template
        prompt = ChatPromptTemplate.from_template("""
        你是一個專業的 AI 助手。請"只"根據以下的上下文資訊來回答使用者的問題。
        如果上下文沒有答案，請直接說「我不知道」。
        請使用繁體中文回答。

        [上下文開始]
        {context}
        [上下文結束]

        使用者問題：{input}
        """)
        
        # 4. 呼叫模型 (Generation)
        final_prompt = prompt.format_messages(context=context_text, input=query)
        response = self.llm.invoke(final_prompt)
        
        return {
            "answer": response.content,
            "context": docs
        }

# --- UI ---
def main():
    st.title("🦙 本機 RAG 系統 (Ollama / Llama 3)")
    st.caption("Powered by Local LLM. 100% Free & Private.")
    
    if "engine" not in st.session_state:
        st.session_state.engine = None
    if "messages" not in st.session_state:
        st.session_state.messages = []

    with st.sidebar:
        st.header("設定")
        st.info("💡 本機模式不需要 API Key")
        
        txt_input = st.text_area("文檔內容", height=250)
        
        if st.button("建立索引"):
            if txt_input:
                try:
                    with st.spinner("正在呼叫 Ollama 進行向量化..."):
                        engine = ManualOllamaEngine()
                        engine.ingest_text(txt_input)
                        st.session_state.engine = engine
                        st.session_state.messages = [] 
                        st.success("索引完成！")
                except Exception as e:
                    st.error(f"錯誤: {e}\n請確認是否有執行 'ollama serve'")
            else:
                st.warning("請輸入文檔內容")

    # 顯示對話
    for msg in st.session_state.messages:
        with st.chat_message(msg["role"]):
            st.write(msg["content"])
            if "context" in msg: # 改用 context 以配合手動模式的 return key
                with st.expander("參考來源"):
                    for doc in msg["context"]:
                        st.info(doc.page_content[:200] + "...")

    # 輸入處理
    if prompt := st.chat_input("請輸入問題..."):
        st.session_state.messages.append({"role": "user", "content": prompt})
        st.chat_message("user").write(prompt)
        
        if st.session_state.engine:
            with st.spinner("Llama 3 正在思考 (本機運算請耐心等待)..."):
                try:
                    result = st.session_state.engine.ask(prompt)
                    answer = result["answer"]
                    
                    st.chat_message("assistant").write(answer)
                    
                    if result["context"]:
                        with st.expander("參考來源"):
                            for doc in result["context"]:
                                st.info(doc.page_content[:200] + "...")

                    st.session_state.messages.append({
                        "role": "assistant", 
                        "content": answer,
                        "context": result["context"]
                    })
                except Exception as e:
                    st.error(f"生成失敗: {e}")
        else:
            st.error("請先建立索引")

if __name__ == "__main__":
    main()