#!/usr/bin/env python3
"""
Quick test to manually trigger RAGFlow LLM and see the debug logs.
This bypasses the voice recognition and turn detection entirely.
"""

import os
import sys
import logging
from llm_module import LLM

# Set up debug logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)

def test_ragflow_input():
    print("🔥 TESTING RAGFLOW INPUT RECEPTION 🔥")
    
    # Check environment variables
    ragflow_api_key = os.getenv("RAGFLOW_API_KEY")
    ragflow_base_url = os.getenv("RAGFLOW_BASE_URL")
    
    print(f"RAGFLOW_API_KEY: {ragflow_api_key[:10] + '...' if ragflow_api_key else 'NOT SET'}")
    print(f"RAGFLOW_BASE_URL: {ragflow_base_url or 'NOT SET'}")
    
    if not ragflow_api_key or not ragflow_base_url:
        print("❌ RAGFlow environment variables not set!")
        print("Please set RAGFLOW_API_KEY and RAGFLOW_BASE_URL")
        return
    
    try:
        # Create RAGFlow LLM instance
        print("\n📋 Creating RAGFlow LLM instance...")
        llm = LLM(
            backend="ragflow",
            model="test-model",  # RAGFlow doesn't actually use this
            system_prompt="You are a helpful assistant."
        )
        
        # Test input
        test_input = "Hello, can you help me with something?"
        print(f"\n💬 Testing with input: '{test_input}'")
        
        # Generate response
        print("\n🚀 Calling LLM.generate()...")
        print("=" * 60)
        
        generator = llm.generate(test_input)
        
        print("🎉 Generator created! Starting to collect response...")
        response = ""
        token_count = 0
        
        for token in generator:
            response += token
            token_count += 1
            if token_count <= 10:  # Print first few tokens
                print(f"Token {token_count}: '{token}'", flush=True)
        
        print("\n" + "=" * 60)
        print(f"✅ COMPLETE RESPONSE ({token_count} tokens):")
        print(response)
        print("=" * 60)
        
    except Exception as e:
        print(f"❌ Error during test: {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    test_ragflow_input()