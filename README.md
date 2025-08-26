# ⚽ Soccer RAG Chatbot

A powerful Retrieval-Augmented Generation (RAG) chatbot specifically designed to answer questions about soccer using comprehensive knowledge bases and advanced AI capabilities.

## 🚀 Features

- **RAG Technology**: Combines retrieval of relevant soccer knowledge with AI generation
- **Multiple Knowledge Sources**: Official rules, Wikipedia content, and custom documents
- **Advanced Vector Search**: Uses ChromaDB for efficient knowledge retrieval
- **Conversation Memory**: Maintains context across multiple interactions
- **Beautiful UI**: Modern Streamlit interface with responsive design
- **Source Transparency**: Shows sources for all answers
- **Configurable AI**: Adjustable temperature and token limits
- **Document Processing**: Support for PDF, TXT, CSV, and web content

## 🏗️ Architecture

```
Soccer RAG Chatbot
├── Document Loader (PDF, Web, Text)
├── Text Processing & Chunking
├── Vector Embeddings (OpenAI)
├── Vector Database (ChromaDB)
├── RAG Chain (LangChain)
├── Web Interface (Streamlit)
└── Conversation Memory
```

## 📋 Prerequisites

- Python 3.8+
- OpenAI API key
- Internet connection (for Wikipedia content)

## 🛠️ Installation

1. **Clone or download the project:**
   ```bash
   cd soccer-rag-chatbot
   ```

2. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

3. **Set up environment variables:**
   Create a `.env` file in the project root:
   ```bash
   OPENAI_API_KEY=your_openai_api_key_here
   ```

## 🚀 Usage

### Option 1: Run with Streamlit (Recommended)
```bash
# Run the enhanced chatbot
streamlit run src/enhanced_soccer_chatbot.py

# Or run the basic version
streamlit run src/soccer_rag.py
```

### Option 2: Use the launcher script
```bash
python run_chatbot.py
```

### Option 3: Direct Python execution
```bash
cd src
python enhanced_soccer_chatbot.py
```

## 🎯 What You Can Ask

The chatbot can answer questions about:

- **Rules & Regulations**: Offside, fouls, penalties, free kicks
- **Game Mechanics**: Match duration, substitutions, extra time
- **Equipment**: Ball specifications, player gear, field dimensions
- **Tournaments**: World Cup, major leagues, competition formats
- **History**: Origins of soccer, rule evolution, major milestones
- **Technology**: VAR, goal-line technology, modern innovations

## 🔧 Configuration

### Knowledge Sources
- **Official Rules Only**: Loads comprehensive soccer rulebook
- **Include Wikipedia**: Adds web-sourced content for broader knowledge

### AI Model Settings
- **Temperature**: Controls response creativity (0.0 = focused, 1.0 = creative)
- **Max Tokens**: Limits response length
- **Memory**: Conversation history retention

## 📁 Project Structure

```
soccer-rag-chatbot/
├── src/
│   ├── soccer_rag.py              # Basic chatbot implementation
│   ├── enhanced_soccer_chatbot.py # Enhanced version with advanced features
│   └── document_loader.py         # Document processing and loading
├── data/                          # Data storage directory
├── docs/                          # Documentation
├── tests/                         # Test files
├── requirements.txt               # Python dependencies
├── run_chatbot.py                # Launcher script
└── README.md                     # This file
```

## 🧪 Testing

Test the chatbot with these sample questions:

1. "What is the offside rule in soccer?"
2. "How long does a soccer match last?"
3. "What equipment do soccer players need?"
4. "How does VAR work in soccer?"
5. "What are the major soccer leagues?"

## 🔍 How RAG Works

1. **Question Processing**: Your question is converted to embeddings
2. **Knowledge Retrieval**: Relevant soccer information is retrieved from the vector database
3. **Context Integration**: Retrieved knowledge is combined with your question
4. **AI Generation**: The AI generates a comprehensive answer using the context
5. **Source Attribution**: Sources are provided for transparency

## 🚨 Troubleshooting

### Common Issues

1. **OpenAI API Key Error**
   - Ensure your `.env` file contains the correct API key
   - Check that the key has sufficient credits

2. **Import Errors**
   - Make sure all dependencies are installed: `pip install -r requirements.txt`
   - Check Python path and virtual environment

3. **Memory Issues**
   - Reduce chunk size in document processing
   - Use smaller knowledge bases for limited memory

4. **Slow Performance**
   - Use local embeddings instead of OpenAI for faster processing
   - Reduce the number of retrieved documents (k parameter)

### Performance Tips

- Use the "Official Rules Only" option for faster loading
- Clear conversation memory periodically
- Adjust temperature and token limits based on your needs

## 🔮 Future Enhancements

- [ ] Local embedding models for offline use
- [ ] Multi-language support
- [ ] Real-time soccer data integration
- [ ] Voice interaction capabilities
- [ ] Mobile app version
- [ ] Custom knowledge base upload

## 🤝 Contributing

Contributions are welcome! Areas for improvement:

- Additional knowledge sources
- Better document processing
- Enhanced UI/UX
- Performance optimizations
- Testing and validation

## 📄 License

This project is open source and available under the MIT License.

## 🙏 Acknowledgments

- **LangChain**: RAG framework and tools
- **OpenAI**: AI models and embeddings
- **Streamlit**: Web interface framework
- **ChromaDB**: Vector database
- **Beautiful Soup**: Web scraping capabilities

## 📞 Support

If you encounter issues or have questions:

1. Check the troubleshooting section above
2. Review the code comments and documentation
3. Ensure all dependencies are correctly installed
4. Verify your OpenAI API key is valid and has credits

---

**⚽ Enjoy chatting about soccer with your new AI assistant!**
