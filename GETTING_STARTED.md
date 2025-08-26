# 🚀 Getting Started with Soccer RAG Chatbot

## Quick Start (5 minutes)

### 1. Install Dependencies
```bash
pip3 install -r requirements.txt
```

### 2. Set up OpenAI API Key
Create a `.env` file in the project root:
```bash
echo "OPENAI_API_KEY=your_actual_api_key_here" > .env
```

### 3. Run the Chatbot
```bash
# Enhanced version (recommended)
streamlit run src/enhanced_soccer_chatbot.py

# Basic version (faster)
streamlit run src/soccer_rag.py
```

## 🎯 What You've Built

You now have a **complete RAG (Retrieval-Augmented Generation) chatbot** specifically designed for soccer knowledge with:

- **🏗️ Advanced Architecture**: LangChain + OpenAI + ChromaDB + Streamlit
- **📚 Rich Knowledge Base**: Official rules, player info, tactics, history
- **🔍 Smart Retrieval**: Vector similarity search for relevant answers
- **💬 Conversational AI**: Memory and context-aware responses
- **🎨 Beautiful UI**: Modern Streamlit interface with real-time chat
- **⚙️ Configurable**: Adjustable AI parameters and knowledge sources

## 🧪 Test Your Setup

### Option 1: Quick Test
```bash
python3 quick_start.py
```

### Option 2: Manual Test
```bash
python3 src/test_chatbot.py
```

### Option 3: Direct Launch
```bash
python3 run_chatbot.py
```

## 🔧 Troubleshooting

### Common Issues & Solutions

1. **"Module not found" errors**
   ```bash
   pip3 install -r requirements.txt
   ```

2. **"OpenAI API key not found"**
   - Create `.env` file with your API key
   - Ensure the file is in the project root

3. **"Streamlit not found"**
   ```bash
   pip3 install streamlit
   ```

4. **Memory/Performance issues**
   - Use "Official Rules Only" option
   - Reduce chunk size in config.py
   - Clear conversation memory periodically

## 📱 Using Your Chatbot

### Sample Questions to Try:
- "What is the offside rule?"
- "How long does a soccer match last?"
- "Who are the greatest soccer players?"
- "What are the main soccer formations?"
- "How does VAR work?"

### Features to Explore:
- **Knowledge Sources**: Switch between rules-only and Wikipedia-enhanced
- **AI Settings**: Adjust temperature and response length
- **Memory Management**: Clear conversation history
- **Source Display**: See where answers come from

## 🚀 Next Steps

### Immediate Improvements:
1. **Add Custom Knowledge**: Upload your own soccer documents
2. **Fine-tune Responses**: Adjust AI parameters for your preferences
3. **Expand Knowledge**: Add more soccer sources and data

### Advanced Features:
1. **Local Embeddings**: Use local models instead of OpenAI
2. **Database Integration**: Connect to soccer databases
3. **Real-time Data**: Live scores and statistics
4. **Multi-language**: Support for other languages

## 🎉 You're All Set!

Your soccer RAG chatbot is ready to use! It combines:
- **Retrieval**: Finds relevant soccer knowledge
- **Generation**: Creates comprehensive answers
- **Memory**: Remembers conversation context
- **Transparency**: Shows sources for all answers

Enjoy chatting about soccer with your new AI assistant! ⚽

---

**Need Help?** Check the main README.md for detailed documentation and troubleshooting.
