#!/usr/bin/env python3
"""
Test script for the Soccer RAG Chatbot
This allows testing the core functionality without the Streamlit interface
"""

import os
import sys
from dotenv import load_dotenv
from document_loader import SoccerDocumentLoader

# Load environment variables
load_dotenv()

def test_document_loader():
    """Test the document loader functionality"""
    print("🧪 Testing Document Loader...")
    
    try:
        loader = SoccerDocumentLoader()
        
        # Test loading soccer rules
        print("📚 Loading soccer rules...")
        rules_docs = loader.load_soccer_rules()
        print(f"✅ Loaded {len(rules_docs)} rules documents")
        
        # Test text splitting
        print("✂️ Testing text splitting...")
        splits = loader.split_documents(rules_docs)
        print(f"✅ Split into {len(splits)} chunks")
        
        # Test with sample text
        print("📝 Testing with sample text...")
        sample_text = "Soccer is a team sport played with a ball between two teams of eleven players."
        text_docs = loader.load_from_text(sample_text)
        print(f"✅ Loaded {len(text_docs)} text documents")
        
        return True
        
    except Exception as e:
        print(f"❌ Document loader test failed: {e}")
        return False

def test_embeddings():
    """Test OpenAI embeddings (requires API key)"""
    print("\n🧪 Testing Embeddings...")
    
    api_key = os.getenv("OPENAI_API_KEY")
    if not api_key:
        print("⚠️ No OpenAI API key found. Skipping embedding test.")
        return True
    
    try:
        from langchain_openai import OpenAIEmbeddings
        
        embeddings = OpenAIEmbeddings(openai_api_key=api_key)
        
        # Test embedding
        test_text = "What is soccer?"
        print(f"🔤 Testing embedding for: '{test_text}'")
        
        embedding = embeddings.embed_query(test_text)
        print(f"✅ Embedding successful! Vector length: {len(embedding)}")
        
        return True
        
    except Exception as e:
        print(f"❌ Embedding test failed: {e}")
        return False

def test_vector_store():
    """Test vector store functionality (requires API key)"""
    print("\n🧪 Testing Vector Store...")
    
    api_key = os.getenv("OPENAI_API_KEY")
    if not api_key:
        print("⚠️ No OpenAI API key found. Skipping vector store test.")
        return True
    
    try:
        from langchain_openai import OpenAIEmbeddings
        from langchain_community.vectorstores import Chroma
        
        # Load documents
        loader = SoccerDocumentLoader()
        docs = loader.load_soccer_rules()
        splits = loader.split_documents(docs)
        
        # Create vector store
        print("🗄️ Creating vector store...")
        embeddings = OpenAIEmbeddings(openai_api_key=api_key)
        vectorstore = Chroma.from_documents(
            documents=splits,
            embedding=embeddings
        )
        
        # Test similarity search
        print("🔍 Testing similarity search...")
        query = "What are the basic rules of soccer?"
        results = vectorstore.similarity_search(query, k=2)
        
        print(f"✅ Found {len(results)} similar documents")
        for i, doc in enumerate(results, 1):
            print(f"   {i}. {doc.page_content[:100]}...")
        
        return True
        
    except Exception as e:
        print(f"❌ Vector store test failed: {e}")
        return False

def main():
    """Run all tests"""
    print("⚽ Soccer RAG Chatbot - Test Suite")
    print("=" * 50)
    
    # Check environment
    api_key = os.getenv("OPENAI_API_KEY")
    if api_key:
        print(f"✅ OpenAI API key found: {api_key[:10]}...")
    else:
        print("⚠️ No OpenAI API key found in .env file")
        print("   Some tests will be skipped")
    
    print()
    
    # Run tests
    tests = [
        ("Document Loader", test_document_loader),
        ("Embeddings", test_embeddings),
        ("Vector Store", test_vector_store)
    ]
    
    passed = 0
    total = len(tests)
    
    for test_name, test_func in tests:
        try:
            if test_func():
                passed += 1
        except Exception as e:
            print(f"❌ {test_name} test crashed: {e}")
    
    print("\n" + "=" * 50)
    print(f"📊 Test Results: {passed}/{total} tests passed")
    
    if passed == total:
        print("🎉 All tests passed! The chatbot is ready to use.")
    else:
        print("⚠️ Some tests failed. Check the errors above.")
    
    if not api_key:
        print("\n💡 To run all tests, create a .env file with your OpenAI API key:")
        print("   OPENAI_API_KEY=your_key_here")

if __name__ == "__main__":
    main()
