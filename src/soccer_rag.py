import os
import json
from typing import List, Dict, Any
from dotenv import load_dotenv
from langchain_openai import OpenAIEmbeddings, ChatOpenAI
from langchain_community.vectorstores import Chroma
from langchain.text_splitter import RecursiveCharacterTextSplitter
from langchain.schema import Document
from langchain.chains import ConversationalRetrievalChain
from langchain.memory import ConversationBufferMemory
import streamlit as st

# Load environment variables
load_dotenv()

class SoccerRAGChatbot:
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
        
    def load_soccer_knowledge(self):
        """Load and process soccer knowledge documents"""
        # Sample soccer knowledge - in a real app, you'd load from files/database
        soccer_docs = [
            "Soccer, also known as football in most countries, is the world's most popular sport with over 4 billion fans globally.",
            "The FIFA World Cup is the most prestigious international soccer tournament, held every four years since 1930.",
            "The modern game of soccer originated in England in the 19th century, with the first official rules established in 1863.",
            "A standard soccer match consists of two 45-minute halves with a 15-minute halftime break.",
            "Each team has 11 players on the field, including one goalkeeper who can use their hands within the penalty area.",
            "The objective is to score goals by getting the ball into the opposing team's net using any part of the body except hands and arms.",
            "Major soccer leagues include the English Premier League, La Liga (Spain), Bundesliga (Germany), Serie A (Italy), and Ligue 1 (France).",
            "Lionel Messi and Cristiano Ronaldo are considered two of the greatest soccer players of all time.",
            "The offside rule prevents attacking players from being behind the last defender when the ball is played to them.",
            "Yellow cards are shown for cautionable offenses, while red cards result in immediate dismissal from the game.",
            "Soccer is played on a rectangular field called a pitch, typically 100-130 meters long and 50-100 meters wide.",
            "The ball used in professional matches must be spherical, made of leather or similar material, and weigh 410-450 grams.",
            "Penalty kicks are awarded for serious fouls committed inside the penalty area and are taken from 11 meters from the goal.",
            "Free kicks can be direct (can score directly) or indirect (must touch another player before scoring).",
            "Corner kicks are awarded when the defending team last touches the ball before it crosses the goal line.",
            "The goalkeeper is the only player allowed to handle the ball within their own penalty area.",
            "Substitutions allow teams to replace players during the match, typically limited to 3-5 per game depending on the competition.",
            "Extra time is added to each half to compensate for time lost due to injuries, substitutions, and other stoppages.",
            "In knockout tournaments, if the score is tied after 90 minutes, the match goes to extra time (30 minutes) and potentially penalties.",
            "The Laws of the Game are the official rules of soccer, maintained by the International Football Association Board (IFAB).",
            "VAR (Video Assistant Referee) technology helps referees make correct decisions on key incidents like goals, penalties, and red cards."
        ]
        
        # Create documents
        documents = [Document(page_content=doc) for doc in soccer_docs]
        
        # Split documents into chunks
        text_splitter = RecursiveCharacterTextSplitter(
            chunk_size=1000,
            chunk_overlap=200
        )
        splits = text_splitter.split_documents(documents)
        
        # Create vector store
        self.vectorstore = Chroma.from_documents(
            documents=splits,
            embedding=self.embeddings
        )
        
        # Create QA chain
        self.qa_chain = ConversationalRetrievalChain.from_llm(
            llm=self.llm,
            retriever=self.vectorstore.as_retriever(search_kwargs={"k": 3}),
            memory=self.memory,
            return_source_documents=True
        )
        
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

def main():
    st.set_page_config(
        page_title="Soccer RAG Chatbot",
        page_icon="⚽",
        layout="wide"
    )
    
    st.title("⚽ Soccer RAG Chatbot")
    st.markdown("Ask me anything about soccer! I have knowledge about rules, history, players, and more.")
    
    # Initialize chatbot
    if "chatbot" not in st.session_state:
        st.session_state.chbot = SoccerRAGChatbot()
        with st.spinner("Loading soccer knowledge..."):
            st.session_state.chbot.load_soccer_knowledge()
        st.success("Soccer knowledge loaded successfully!")
    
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
                response = st.session_state.chbot.chat(prompt)
                st.markdown(response["answer"])
                
                # Show sources if available
                if response["sources"]:
                    with st.expander("📚 Sources"):
                        for i, source in enumerate(response["sources"], 1):
                            st.markdown(f"**Source {i}:** {source}")
        
        # Add assistant response to chat history
        st.session_state.messages.append({"role": "assistant", "content": response["answer"]})
    
    # Sidebar with information
    with st.sidebar:
        st.header("ℹ️ About")
        st.markdown("""
        This is a RAG (Retrieval-Augmented Generation) chatbot 
        specifically trained on soccer knowledge.
        
        **Features:**
        - Soccer rules and regulations
        - Historical information
        - Player and team facts
        - Game mechanics
        - Tournament details
        
        **How it works:**
        1. Your question is processed
        2. Relevant soccer knowledge is retrieved
        3. AI generates a comprehensive answer
        4. Sources are provided for transparency
        """)
        
        st.header("🔧 Setup")
        st.markdown("""
        Make sure you have your OpenAI API key 
        set in a `.env` file:
        
        ```
        OPENAI_API_KEY=your_key_here
        ```
        """)

if __name__ == "__main__":
    main()
