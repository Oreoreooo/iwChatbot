    #!/usr/bin/env python3
"""
TTS引擎测试和诊断脚本
Quick TTS Engine Test and Diagnostic Script
"""

import sys
import time
import os
sys.path.append('/home/theo/Workspace/RealtimeVoiceChat/code')

def test_tts_engine(engine_name, test_text="Hello, this is a test."):
    """测试指定的TTS引擎"""
    print(f"\n🎵 测试 {engine_name} 引擎...")
    print("=" * 40)
    
    try:
        from audio_module import AudioProcessor
        
        start_time = time.time()
        audio_processor = AudioProcessor(engine=engine_name)
        init_time = time.time() - start_time
        
        print(f"✅ {engine_name} 初始化成功 ({init_time:.2f}s)")
        print(f"📝 测试文本: '{test_text}'")
        
        # Test synthesis
        synthesis_start = time.time()
        audio_processor.synthesize_text(test_text)
        
        # Wait for first chunk or timeout
        timeout = 10.0
        start_wait = time.time()
        chunk_count = 0
        
        while time.time() - start_wait < timeout:
            try:
                # Try to get a chunk
                if not audio_processor.audio_chunks.empty():
                    chunk = audio_processor.audio_chunks.get_nowait()
                    if chunk_count == 0:
                        first_chunk_time = time.time() - synthesis_start
                        print(f"🎉 首个音频块生成: {first_chunk_time:.2f}s")
                    chunk_count += 1
                    
                    if chunk_count >= 5:  # Get a few chunks then stop
                        break
                        
                time.sleep(0.1)
            except:
                time.sleep(0.1)
                
        total_time = time.time() - synthesis_start
        
        if chunk_count > 0:
            print(f"✅ 成功生成 {chunk_count} 个音频块 ({total_time:.2f}s)")
            print(f"🚀 {engine_name} 引擎工作正常")
            return True
        else:
            print(f"❌ {timeout}秒内未收到音频块")
            print(f"💥 {engine_name} 引擎可能卡住")
            return False
            
    except Exception as e:
        print(f"❌ {engine_name} 引擎错误: {e}")
        return False
    finally:
        # Cleanup
        try:
            if 'audio_processor' in locals():
                audio_processor.stop_event.set()
        except:
            pass

def test_all_engines():
    """测试所有可用的TTS引擎"""
    print("🧪 TTS引擎兼容性测试")
    print("=" * 50)
    
    engines = ["kokoro", "orpheus", "coqui"]
    test_text = "Yes, the engineering faculty evolved from hand"
    results = {}
    
    for engine in engines:
        results[engine] = test_tts_engine(engine, test_text)
        time.sleep(2)  # Give time between tests
    
    print("\n📊 测试结果总结:")
    print("=" * 30)
    working_engines = []
    
    for engine, success in results.items():
        status = "✅ 正常" if success else "❌ 失败"
        print(f"{engine:8s}: {status}")
        if success:
            working_engines.append(engine)
    
    print(f"\n💡 推荐使用引擎: {working_engines}")
    
    if "kokoro" in working_engines:
        print("🎯 建议: 使用 kokoro (快速且稳定)")
    elif "orpheus" in working_engines:
        print("🎯 建议: 使用 orpheus (高质量)")
    elif working_engines:
        print(f"🎯 建议: 使用 {working_engines[0]}")
    else:
        print("⚠️ 警告: 所有TTS引擎都有问题，需要检查依赖")
    
    return working_engines

def fix_server_tts_engine(recommended_engine):
    """修复server.py中的TTS引擎设置"""
    server_file = "/home/theo/Workspace/RealtimeVoiceChat/code/server.py"
    
    try:
        with open(server_file, 'r') as f:
            content = f.read()
        
        # Update TTS_START_ENGINE line
        lines = content.split('\n')
        for i, line in enumerate(lines):
            if line.strip().startswith('TTS_START_ENGINE = ') and not line.strip().startswith('#'):
                lines[i] = f'TTS_START_ENGINE = "{recommended_engine}"'
                break
        
        with open(server_file, 'w') as f:
            f.write('\n'.join(lines))
            
        print(f"✅ server.py 已更新为使用 {recommended_engine} 引擎")
        return True
    except Exception as e:
        print(f"❌ 更新server.py失败: {e}")
        return False

if __name__ == "__main__":
    print("🎤 语音合成引擎诊断工具")
    print("=" * 50)
    
    # Test the problematic text from the logs
    problematic_text = "Yes, the engineering faculty evolved from hand"
    print(f"🔍 使用问题文本测试: '{problematic_text}'")
    
    working_engines = test_all_engines()
    
    if working_engines:
        recommended = working_engines[0]
        print(f"\n🔧 自动配置推荐引擎: {recommended}")
        
        # Don't auto-fix, just recommend
        print(f"\n📝 手动更新建议:")
        print(f"在 server.py 中设置: TTS_START_ENGINE = \"{recommended}\"")
        print("\n🔄 然后重启服务器应用新设置")
    else:
        print("\n💥 所有引擎都失败 - 需要检查 RealtimeTTS 安装")
        print("建议运行: pip install RealtimeTTS")
    
    print("\n" + "=" * 50)