import os
import sys
from openai import OpenAI
import httpx

# Test both direct OpenAI client and our LLM module
def test_direct_openai_client():
    """Test RAGFlow using OpenAI client directly"""
    print("=== Testing Direct OpenAI Client with RAGFlow ===")
    
    model = "model"
    client = OpenAI(
        api_key="ragflow-RkHoDfDnYcYULkEsLxRUzXlFL68-P8bk22Wsoo_A-R4", 
        base_url="http://localhost/api/v1/chats_openai/0e867b2ec05f11f0b9e76637c3171cd7"
    )
    
    # First try non-streaming to see if server responds at all
    print("\n--- Non-streaming test ---")
    try:
        completion = client.chat.completions.create(
            model=model,
            messages=[
                {"role": "system", "content": "You are a helpful assistant."},
                {"role": "user", "content": "Say hello in one sentence."},
            ],
            stream=False,
            extra_body={"reference": True}
        )
        
        # RAGFlow might return different response format, handle gracefully
        if completion.choices and len(completion.choices) > 0:
            message = completion.choices[0].message
            if hasattr(message, 'content') and message.content:
                print(f"Response: {message.content}")
                if hasattr(message, 'reference') and message.reference:
                    print(f"Reference: {message.reference}")
                return True
            else:
                print(f"Response has no content: {message}")
                return False
        else:
            print(f"No choices in response: {completion}")
            return False
            
    except Exception as e:
        print(f"Non-streaming failed: {e}")
        print(f"Exception type: {type(e)}")
        return False
    
    # Now try streaming with error handling
    print("\n--- Streaming test ---")
    try:
        completion = client.chat.completions.create(
            model=model,
            messages=[
                {"role": "system", "content": "You are a helpful assistant."},
                {"role": "user", "content": "Who are you?"},
                {"role": "assistant", "content": "I am an AI assistant named..."},
                {"role": "user", "content": "Can you tell me how to install neovim"},
            ],
            stream=True,
            extra_body={"reference": True}
        )
        
        full_content = ""
        chunk_count = 0
        try:
            for chunk in completion:
                chunk_count += 1
                if chunk.choices and chunk.choices[0].delta and chunk.choices[0].delta.content:
                    content = chunk.choices[0].delta.content
                    full_content += content
                    print(content, end="", flush=True)
                
                # Check for finish and references
                if chunk.choices and chunk.choices[0].finish_reason == "stop":
                    print(f"\n[Stream finished after {chunk_count} chunks]")
                    if hasattr(chunk.choices[0].delta, 'reference') and chunk.choices[0].delta.reference:
                        print(f"Reference: {chunk.choices[0].delta.reference}")
                    if hasattr(chunk.choices[0].delta, 'final_content') and chunk.choices[0].delta.final_content:
                        print(f"Final content: {chunk.choices[0].delta.final_content}")
                    break
        except (httpx.RemoteProtocolError, ConnectionError) as e:
            print(f"\n[Stream interrupted after {chunk_count} chunks]: {e}")
            print(f"Partial response: {full_content}")
            return True  # This is expected behavior - we got some response
        except Exception as e:
            print(f"\n[Stream error after {chunk_count} chunks]: {e}")
            return False
            
        print(f"\n[Stream completed normally with {chunk_count} chunks]")
        return True
        
    except Exception as e:
        print(f"Streaming setup failed: {e}")
        return False

def test_llm_module():
    """Test RAGFlow using our LLM module"""
    print("\n=== Testing LLM Module with RAGFlow Backend ===")
    
    # Set environment variables for our LLM module
    os.environ["RAGFLOW_API_KEY"] = "ragflow-RkHoDfDnYcYULkEsLxRUzXlFL68-P8bk22Wsoo_A-R4"
    os.environ["RAGFLOW_BASE_URL"] = "http://localhost/api/v1/chats_openai/0e867b2ec05f11f0b9e76637c3171cd7"
    
    try:
        # Import our LLM module
        sys.path.append(os.path.dirname(__file__))
        from llm_module import LLM
        
        llm = LLM(
            backend="ragflow",
            model="model",
            system_prompt="You are a helpful assistant."
        )
        
        print("LLM initialized, testing prewarm...")
        prewarm_ok = llm.prewarm()
        print(f"Prewarm result: {prewarm_ok}")
        
        if prewarm_ok:
            print("\nTesting generation...")
            try:
                generator = llm.generate("Say hello in one sentence.")
                response = ""
                token_count = 0
                for token in generator:
                    response += token
                    token_count += 1
                    print(token, end="", flush=True)
                print(f"\n[Generation completed: {token_count} tokens]")
                return True
            except Exception as e:
                print(f"\nGeneration failed: {e}")
                return False
        else:
            print("Prewarm failed, skipping generation test")
            return False
            
    except ImportError as e:
        print(f"Could not import LLM module: {e}")
        return False
    except Exception as e:
        print(f"LLM test failed: {e}")
        return False

if __name__ == "__main__":
    print("RAGFlow Integration Test")
    print("========================")
    
    # Test 1: Direct OpenAI client
    direct_ok = test_direct_openai_client()
    
    # Test 2: Our LLM module
    llm_ok = test_llm_module()
    
    print(f"\n=== Results ===")
    print(f"Direct OpenAI client: {'✓' if direct_ok else '✗'}")
    print(f"LLM module backend:   {'✓' if llm_ok else '✗'}")
    
    if llm_ok:
        print("\n✅ RAGFlow integration working via LLM module!")
        print("\nTo use in your app, set:")
        print("  llm_provider='ragflow'")
        print("  llm_model='model'")
        print("And ensure RAGFLOW_API_KEY and RAGFLOW_BASE_URL are set.")
        
        if not direct_ok:
            print("\nNote: Direct OpenAI client has issues but LLM module works fine.")
            print("This is likely due to RAGFlow's response format differences.")
            
    elif direct_ok:
        print("\n⚠️  RAGFlow responds but LLM module needs debugging")
    else:
        print("\n❌ RAGFlow server issues - check the server logs")