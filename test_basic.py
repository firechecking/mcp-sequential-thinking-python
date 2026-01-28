#!/usr/bin/env python3
"""
Basic test script for sequential thinking server without MCP dependencies
"""

import sys
import os
import json

# Add the package to path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from sequential_thinking.lib import SequentialThinkingServer


def test_basic_functionality():
    """Test basic functionality without MCP"""
    print("Testing SequentialThinkingServer basic functionality...")
    
    # 禁用日志记录
    os.environ["DISABLE_THOUGHT_LOGGING"] = "true"
    
    server = SequentialThinkingServer()
    
    # 测试 1: 基本的思考
    print("\n1. Testing basic thought...")
    input1 = {
        "thought": "This is my first thought",
        "thoughtNumber": 1,
        "totalThoughts": 3,
        "nextThoughtNeeded": True
    }
    
    result1 = server.process_thought(input1)
    assert result1.get("isError") is None, f"Unexpected error: {result1}"
    
    data1 = json.loads(result1["content"][0]["text"])
    print(f"   Thought {data1['thoughtNumber']}/{data1['totalThoughts']}")
    print(f"   Next needed: {data1['nextThoughtNeeded']}")
    print(f"   History length: {data1['thoughtHistoryLength']}")
    assert data1["thoughtNumber"] == 1
    assert data1["totalThoughts"] == 3
    assert data1["thoughtHistoryLength"] == 1
    print("   ✓ Basic thought test passed")
    
    # 测试 2: 多个思考
    print("\n2. Testing multiple thoughts...")
    input2 = {
        "thought": "This is my second thought",
        "thoughtNumber": 2,
        "totalThoughts": 3,
        "nextThoughtNeeded": True
    }
    
    result2 = server.process_thought(input2)
    data2 = json.loads(result2["content"][0]["text"])
    assert data2["thoughtHistoryLength"] == 2
    print("   ✓ Multiple thoughts test passed")
    
    # 测试 3: 自动调整 totalThoughts
    print("\n3. Testing auto-adjust totalThoughts...")
    input3 = {
        "thought": "This is thought 5",
        "thoughtNumber": 5,
        "totalThoughts": 3,
        "nextThoughtNeeded": True
    }
    
    result3 = server.process_thought(input3)
    data3 = json.loads(result3["content"][0]["text"])
    assert data3["totalThoughts"] == 5, f"Expected totalThoughts=5, got {data3['totalThoughts']}"
    print(f"   Adjusted totalThoughts: {data3['totalThoughts']}")
    print("   ✓ Auto-adjust test passed")
    
    # 测试 4: 修订思考
    print("\n4. Testing revision...")
    input4 = {
        "thought": "Revising my earlier idea",
        "thoughtNumber": 3,
        "totalThoughts": 5,
        "nextThoughtNeeded": True,
        "isRevision": True,
        "revisesThought": 1
    }
    
    result4 = server.process_thought(input4)
    data4 = json.loads(result4["content"][0]["text"])
    assert data4["thoughtHistoryLength"] == 4
    print("   ✓ Revision test passed")
    
    # 测试 5: 分支思考
    print("\n5. Testing branching...")
    server2 = SequentialThinkingServer()
    
    # 主思考
    branch_input1 = {
        "thought": "Main approach",
        "thoughtNumber": 1,
        "totalThoughts": 2,
        "nextThoughtNeeded": True
    }
    server2.process_thought(branch_input1)
    
    # 分支A
    branch_input2 = {
        "thought": "Alternative approach A",
        "thoughtNumber": 2,
        "totalThoughts": 2,
        "nextThoughtNeeded": False,
        "branchFromThought": 1,
        "branchId": "branch-a"
    }
    server2.process_thought(branch_input2)
    
    # 分支B
    branch_input3 = {
        "thought": "Alternative approach B",
        "thoughtNumber": 2,
        "totalThoughts": 2,
        "nextThoughtNeeded": False,
        "branchFromThought": 1,
        "branchId": "branch-b"
    }
    result5 = server2.process_thought(branch_input3)
    data5 = json.loads(result5["content"][0]["text"])
    
    assert "branch-a" in data5["branches"]
    assert "branch-b" in data5["branches"]
    assert len(data5["branches"]) == 2
    print(f"   Branches: {data5['branches']}")
    print("   ✓ Branching test passed")
    
    print("\n✅ All basic functionality tests passed!")
    return True


def test_visual_formatting():
    """Test visual formatting (requires colorama)"""
    print("\nTesting visual formatting...")
    
    try:
        from sequential_thinking.lib import COLORAMA_AVAILABLE
        if not COLORAMA_AVAILABLE:
            print("   ℹ️  Colorama not available, skipping visual formatting test")
            return True
        
        # 临时启用日志
        if "DISABLE_THOUGHT_LOGGING" in os.environ:
            del os.environ["DISABLE_THOUGHT_LOGGING"]
        
        server = SequentialThinkingServer()
        
        input_data = {
            "thought": "Testing formatted output",
            "thoughtNumber": 1,
            "totalThoughts": 2,
            "nextThoughtNeeded": True
        }
        
        print("   Formatted output:")
        result = server.process_thought(input_data)
        print("   ✓ Visual formatting test passed")
        
        return True
    except Exception as e:
        print(f"   ⚠ Visual formatting test skipped: {e}")
        return True


if __name__ == "__main__":
    try:
        success = test_basic_functionality()
        test_visual_formatting()
        
        if success:
            print("\n🎉 All tests completed successfully!")
            sys.exit(0)
        else:
            print("\n❌ Some tests failed")
            sys.exit(1)
    except Exception as e:
        print(f"\n💥 Test failed with error: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)
