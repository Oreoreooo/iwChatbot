#!/usr/bin/env python3
"""
TTS引擎切换和重启指南
Quick Fix for TTS Engine Stuck Issue
"""

def print_fix_summary():
    print("🔧 TTS引擎卡死问题 - 快速修复")
    print("=" * 50)
    print()
    print("🎯 问题诊断:")
    print("• RAGFlow LLM正常工作 ✅")
    print("• 生成响应成功 ✅") 
    print("• coqui TTS引擎卡死 ❌")
    print("• 在'synthesizing'步骤停止")
    print()
    
    print("🛠️ 已应用修复:")
    print("• 切换TTS引擎: coqui → kokoro")
    print("• kokoro引擎更稳定快速")
    print()
    
    print("⚡ 立即解决步骤:")
    print("1. 停止当前服务器 (Ctrl+C)")
    print("2. 重启服务器:")
    print("   cd /home/theo/Workspace/RealtimeVoiceChat")
    print("   /home/theo/Workspace/RealtimeVoiceChat/venv/bin/python code/server.py")
    print()
    print("3. 重新测试语音对话:")
    print("   • 浏览器访问: http://localhost:8000")
    print("   • 说: 'Do you know the development of engineering faculty?'")
    print("   • 应该听到完整回答")
    print()
    
    print("🎵 TTS引擎对比:")
    print("• kokoro: 快速、稳定 ⭐⭐⭐⭐⭐")
    print("• orpheus: 高质量、较慢 ⭐⭐⭐⭐")
    print("• coqui: 质量好但不稳定 ⭐⭐⭐")
    print()
    
    print("📊 预期改进:")
    print("• 无TTS卡死问题")
    print("• 更快的语音响应")
    print("• 更稳定的运行")
    print()

def verify_current_settings():
    """验证当前设置"""
    print("🔍 验证当前配置:")
    print("-" * 30)
    
    try:
        with open("/home/theo/Workspace/RealtimeVoiceChat/code/server.py", 'r') as f:
            content = f.read()
            
        # Find TTS_START_ENGINE setting
        for line in content.split('\n'):
            if line.strip().startswith('TTS_START_ENGINE = ') and not line.strip().startswith('#'):
                engine = line.split('=')[1].strip().strip('"').strip("'")
                print(f"当前TTS引擎: {engine}")
                
                if engine == "kokoro":
                    print("✅ 已设置为推荐的kokoro引擎")
                elif engine == "coqui":
                    print("⚠️ 仍在使用有问题的coqui引擎")
                    print("💡 建议手动修改为: TTS_START_ENGINE = \"kokoro\"")
                else:
                    print(f"ℹ️ 当前使用{engine}引擎")
                break
        else:
            print("❓ 未找到TTS引擎设置")
            
    except Exception as e:
        print(f"❌ 读取配置失败: {e}")

def print_monitoring_tips():
    print("\n📈 重启后监控要点:")
    print("-" * 30)
    print("✅ 正常日志应显示:")
    print("   • 'Starting engine: kokoro'")
    print("   • TTS合成完成而不卡死")
    print("   • 'stream start' 后有音频数据")
    print()
    print("❌ 如果仍有问题检查:")
    print("   • CPU/内存使用率")
    print("   • RealtimeTTS库版本")
    print("   • 系统音频驱动")

if __name__ == "__main__":
    print_fix_summary()
    verify_current_settings()
    print_monitoring_tips()
    
    print("\n🚀 准备重启服务器测试修复效果！")
    print("=" * 50)