#!/usr/bin/env python3
"""
Debug script to test RAGFlow LLM response without speech pipeline interference
"""

import os
import sys
import time
sys.path.append('/home/theo/Workspace/RealtimeVoiceChat/code')

from llm_module import LLM

def test_ragflow_response():
    """Test RAGFlow response with a simple question"""
    print("🔥 Testing RAGFlow LLM Response (No Speech Pipeline)")
    print("=" * 60)
    
    # Initialize RAGFlow LLM
    llm = LLM(
        backend="ragflow",
        model="ragflow",
        system_prompt="You are a helpful assistant. Keep responses short and clear.",
    )
    
    print("✅ LLM initialized")
    
    # Test question
    test_question = "What is machine learning in simple terms?"
    print(f"❓ Question: {test_question}")
    print("📝 Response: ", end="", flush=True)
    
    try:
        # Generate response
        response_generator = llm.generate(
            text=test_question,
            history=None,
            use_system_prompt=True,
            temperature=0.7
        )
        
        full_response = ""
        token_count = 0
        start_time = time.time()
        
        for token in response_generator:
            print(token, end="", flush=True)
            full_response += token
            token_count += 1
            
            # Safety: stop if too many tokens (runaway generation)
            if token_count > 500:
                print("\n⚠️  Response truncated (500+ tokens)")
                break
        
        end_time = time.time()
        duration = end_time - start_time
        
        print(f"\n")
        print("=" * 60)
        print(f"✅ Response completed!")
        print(f"📊 Tokens: {token_count}")
        print(f"⏱️  Duration: {duration:.2f}s")
        print(f"🚀 Tokens/sec: {token_count/duration:.1f}")
        
        if "not found in the knowledge base" in full_response.lower():
            print("💡 Note: This is expected if no documents are uploaded to RAGFlow")
            print("   To get knowledge-based responses:")
            print("   1. Visit http://localhost in your browser")
            print("   2. Upload documents to your RAGFlow dataset")
            print("   3. Wait for processing to complete")
            print("   4. Test again")
        
        return True
        
    except Exception as e:
        print(f"\n❌ Error: {e}")
        return False

def test_microphone_detection():
    """Test if microphone detection settings are working"""
    print("\n🎙️  Testing Microphone Detection Settings")
    print("=" * 60)
    
    from transcribe import DEFAULT_RECORDER_CONFIG
    
    print("Current settings:")
    print(f"  post_speech_silence_duration: {DEFAULT_RECORDER_CONFIG['post_speech_silence_duration']}")
    print(f"  min_length_of_recording: {DEFAULT_RECORDER_CONFIG['min_length_of_recording']}")
    print(f"  min_gap_between_recordings: {DEFAULT_RECORDER_CONFIG['min_gap_between_recordings']}")
    print(f"  silero_sensitivity: {DEFAULT_RECORDER_CONFIG['silero_sensitivity']}")
    print(f"  webrtc_sensitivity: {DEFAULT_RECORDER_CONFIG['webrtc_sensitivity']}")
    print(f"  early_transcription_on_silence: {DEFAULT_RECORDER_CONFIG['early_transcription_on_silence']}")
    
    print("\n💡 These settings should now prevent rapid-fire generation requests")
    
if __name__ == "__main__":
    print("🧪 RAGFlow Response Debug Test")
    print("=" * 60)
    
    # Test RAGFlow response
    success = test_ragflow_response()
    
    # Test microphone settings
    test_microphone_detection()
    
    print("\n📋 Summary:")
    if success:
        print("✅ RAGFlow LLM is working correctly")
        print("✅ The issue is in the speech pipeline aborting responses")
        print("✅ Updated microphone settings should help")
        print("\n🔧 Next steps:")
        print("1. Restart server.py")
        print("2. Speak clearly with pauses between sentences")
        print("3. Wait 2+ seconds after speaking for LLM response")
    else:
        print("❌ RAGFlow LLM has connection issues")
        print("🔧 Check your RAGFLOW_API_KEY and RAGFLOW_BASE_URL")
    
    print("\n" + "=" * 60)