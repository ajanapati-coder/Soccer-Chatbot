import os
import streamlit as st
from typing import List, Dict, Any
from dotenv import load_dotenv
from langchain_openai import OpenAIEmbeddings, ChatOpenAI
from langchain_community.vectorstores import Chroma
from langchain.chains import ConversationalRetrievalChain
from langchain.memory import ConversationBufferMemory
from document_loader import SoccerDocumentLoader

# Load environment variables
load_dotenv()

class EnhancedSoccerChatbot:
    def __init__(self):
        self.embeddings = OpenAIEmbeddings(
            openai_api_key=os.getenv("OPENAI_API_KEY")
        )
        self.llm = ChatOpenAI(
            openai_api_key=os.getenv("OPENAI_API_KEY"),
            model_name="gpt-3.5-turbo",
            temperature=0.7
        )
        self.vectorstore = None
        self.qa_chain = None
        self.memory = ConversationBufferMemory(
            memory_key="chat_history",
            return_messages=True
        )
        self.document_loader = SoccerDocumentLoader()
        
    def load_soccer_knowledge(self, use_wikipedia: bool = False):
        """Load soccer knowledge from various sources"""
        with st.spinner("Loading soccer knowledge..."):
            try:
                # Load documents
                if use_wikipedia:
                    documents = self.document_loader.load_all_soccer_content()
                else:
                    documents = self.document_loader.load_soccer_rules()
                
                # Split documents
                splits = self.document_loader.split_documents(documents)
                
                # Create vector store
                self.vectorstore = Chroma.from_documents(
                    documents=splits,
                    embedding=self.embeddings
                )
                
                # Create QA chain
                self.qa_chain = ConversationalRetrievalChain.from_llm(
                    llm=self.llm,
                    retriever=self.vectorstore.as_retriever(search_kwargs={"k": 5}),
                    memory=self.memory,
                    return_source_documents=True,
                    verbose=True
                )
                
                return len(splits)
                
            except Exception as e:
                st.error(f"Error loading soccer knowledge: {str(e)}")
                return 0
    
    def chat(self, question: str) -> Dict[str, Any]:
        """Process a chat question and return the response"""
        if not self.qa_chain:
            return {
                "answer": "I'm sorry, but I haven't loaded my soccer knowledge yet. Please wait a moment.",
                "sources": []
            }
        
        try:
            result = self.qa_chain({"question": question})
            return {
                "answer": result["answer"],
                "sources": [doc.page_content for doc in result.get("source_documents", [])]
            }
        except Exception as e:
            return {
                "answer": f"I encountered an error: {str(e)}",
                "sources": []
            }
    
    def get_similar_questions(self, question: str, k: int = 3) -> List[str]:
        """Get similar questions from the knowledge base"""
        if not self.vectorstore:
            return []
        
        try:
            # Find similar documents
            similar_docs = self.vectorstore.similarity_search(question, k=k)
            return [doc.page_content[:100] + "..." for doc in similar_docs]
        except Exception as e:
            return []
    
    def clear_memory(self):
        """Clear the conversation memory"""
        self.memory.clear()

def main():
    st.set_page_config(
        page_title="Enhanced Soccer RAG Chatbot",
        page_icon="⚽",
        layout="wide",
        initial_sidebar_state="expanded"
    )
    
    st.title("⚽ Enhanced Soccer RAG Chatbot")
    st.markdown("Ask me anything about soccer! I have comprehensive knowledge about rules, history, players, and more.")
    
    # Sidebar configuration
    with st.sidebar:
        st.header("⚙️ Configuration")
        
        # Knowledge source selection
        knowledge_source = st.selectbox(
            "Knowledge Source",
            ["Official Rules Only", "Include Wikipedia Content"],
            help="Choose what soccer knowledge to load"
        )
        
        use_wikipedia = knowledge_source == "Include Wikipedia Content"
        
        # Model configuration
        st.subheader("🤖 Model Settings")
        temperature = st.slider("Temperature", 0.0, 1.0, 0.7, 0.1,
                              help="Higher values make responses more creative, lower values make them more focused")
        
        max_tokens = st.slider("Max Tokens", 100, 1000, 500, 50,
                              help="Maximum length of the response")
        
        # Initialize chatbot
        if "enhanced_chatbot" not in st.session_state:
            st.session_state.enhanced_chatbot = EnhancedSoccerChatbot()
            st.session_state.enhanced_chatbot.llm.temperature = temperature
            st.session_state.enhanced_chatbot.llm.max_tokens = max_tokens
            
            # Load knowledge
            num_chunks = st.session_state.enhanced_chatbot.load_soccer_knowledge(use_wikipedia)
            if num_chunks > 0:
                st.success(f"✅ Loaded {num_chunks} knowledge chunks!")
        
        # Reload knowledge button
        if st.button("🔄 Reload Knowledge"):
            with st.spinner("Reloading..."):
                num_chunks = st.session_state.enhanced_chatbot.load_soccer_knowledge(use_wikipedia)
                if num_chunks > 0:
                    st.success(f"✅ Reloaded {num_chunks} knowledge chunks!")
        
        # Clear memory button
        if st.button("🧹 Clear Memory"):
            st.session_state.enhanced_chatbot.clear_memory()
            st.session_state.messages = []
            st.success("Memory cleared!")
        
        st.header("ℹ️ About")
        st.markdown("""
        **Enhanced RAG Features:**
        - Multiple knowledge sources
        - Document processing
        - Web scraping capabilities
        - Advanced vector search
        - Conversation memory
        
        **Knowledge Base:**
        - Official soccer rules
        - Historical information
        - Player and team facts
        - Game mechanics
        - Tournament details
        """)
        
        st.header("🔧 Setup")
        st.markdown("""
        Make sure you have your OpenAI API key 
        set in a `.env` file:
        
        ```
        OPENAI_API_KEY=your_key_here
        ```
        """)
    
    # Main chat interface
    col1, col2 = st.columns([3, 1])
    
    with col1:
        # Initialize chat history
        if "messages" not in st.session_state:
            st.session_state.messages = []
        
        # Display chat history
        for message in st.session_state.messages:
            with st.chat_message(message["role"]):
                st.markdown(message["content"])
        
        # Chat input
        if prompt := st.chat_input("Ask me about soccer..."):
            # Add user message to chat history
            st.session_state.messages.append({"role": "user", "content": prompt})
            with st.chat_message("user"):
                st.markdown(prompt)
            
            # Get bot response
            with st.chat_message("assistant"):
                with st.spinner("Thinking..."):
                    response = st.session_state.enhanced_chatbot.chat(prompt)
                    st.markdown(response["answer"])
                    
                    # Show sources if available
                    if response["sources"]:
                        with st.expander("📚 Sources"):
                            for i, source in enumerate(response["sources"], 1):
                                st.markdown(f"**Source {i}:** {source}")
            
            # Add assistant response to chat history
            st.session_state.messages.append({"role": "assistant", "content": response["answer"]})
    
    with col2:
        st.header("💡 Suggestions")
        
        # Quick question suggestions
        suggestions = [
            "What are the basic rules of soccer?",
            "How does the offside rule work?",
            "What is a penalty kick?",
            "How long is a soccer match?",
            "What equipment do players need?",
            "How does VAR work?",
            "What are the major soccer leagues?",
            "How do substitutions work?"
        ]
        
        for suggestion in suggestions:
            if st.button(suggestion, key=f"sugg_{suggestion[:20]}"):
                st.session_state.messages.append({"role": "user", "content": suggestion})
                st.rerun()
        
        st.header("🔍 Similar Questions")
        if "last_question" in st.session_state and st.session_state.last_question:
            similar = st.session_state.enhanced_chatbot.get_similar_questions(
                st.session_state.last_question
            )
            for i, sim in enumerate(similar, 1):
                st.markdown(f"**{i}.** {sim}")
    
    # Footer
    st.markdown("---")
    st.markdown(
        "Built with ❤️ using LangChain, OpenAI, and Streamlit | "
        "Powered by RAG (Retrieval-Augmented Generation)"
    )

if __name__ == "__main__":
    main()
