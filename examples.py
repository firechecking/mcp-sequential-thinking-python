#!/usr/bin/env python3
"""
Example usage of the Sequential Thinking MCP Server (Python)

This script demonstrates how to use the sequential thinking server
for solving complex problems step by step.
"""

import sys
import os
import json

# Add the package to path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from sequential_thinking.lib import SequentialThinkingServer


def solve_math_problem():
    """Example: Solving a math problem using sequential thinking"""
    print("🔢 Example 1: Solving a Math Problem")
    print("=" * 50)
    
    # 禁用日志输出
    os.environ["DISABLE_THOUGHT_LOGGING"] = "false"
    
    server = SequentialThinkingServer()
    
    # 问题：一个长方形的长是宽的2倍，周长是30米，求面积
    problem = "一个长方形的长是宽的2倍，周长是30米，求面积"
    
    print(f"Problem: {problem}\n")
    
    # 第1步：理解问题
    step1 = {
        "thought": f"理解问题：{problem}。这是一个长方形问题，需要求面积。已知条件：1) 长是宽的2倍；2) 周长为30米。设宽为x米，则长为2x米。",
        "thoughtNumber": 1,
        "totalThoughts": 4,
        "nextThoughtNeeded": True
    }
    
    result1 = server.process_thought(step1)
    data1 = json.loads(result1["content"][0]["text"])
    print(f"Step 1: 理解问题")
    print(f"  Current: {data1['thoughtNumber']}/{data1['totalThoughts']}")
    
    # 第2步：建立方程
    step2 = {
        "thought": "根据周长公式：周长 = 2×(长+宽) = 2×(2x + x) = 6x。已知周长是30米，所以6x = 30，解得x = 5米（宽）。",
        "thoughtNumber": 2,
        "totalThoughts": 4,
        "nextThoughtNeeded": True
    }
    
    result2 = server.process_thought(step2)
    data2 = json.loads(result2["content"][0]["text"])
    print(f"Step 2: 建立方程")
    print(f"  Current: {data2['thoughtNumber']}/{data2['totalThoughts']}")
    
    # 第3步：计算结果
    step3 = {
        "thought": "计算结果：宽为5米，长为10米。验证周长：2×(10+5) = 30米，符合题意。面积 = 长×宽 = 10×5 = 50平方米。",
        "thoughtNumber": 3,
        "totalThoughts": 4,
        "nextThoughtNeeded": True
    }
    
    result3 = server.process_thought(step3)
    data3 = json.loads(result3["content"][0]["text"])
    print(f"Step 3: 计算结果")
    print(f"  Current: {data3['thoughtNumber']}/{data3['totalThoughts']}")
    
    # 第4步：总结
    step4 = {
        "thought": "\ud83c\udfaf 最终答案：这个长方形的面积是50平方米。解决了问题，过程完整。",
        "thoughtNumber": 4,
        "totalThoughts": 4,
        "nextThoughtNeeded": False
    }
    
    result4 = server.process_thought(step4)
    data4 = json.loads(result4["content"][0]["text"])
    print(f"Step 4: 总结")
    print(f"  Current: {data4['thoughtNumber']}/{data4['totalThoughts']}")
    print(f"  Next needed: {data4['nextThoughtNeeded']}")
    print(f"  History length: {data4['thoughtHistoryLength']}")
    
    print("\n✅ Math problem solved using sequential thinking!\n")


def analyze_technology_choice():
    """Example: Technology stack decision making"""
    print("💻 Example 2: Technology Stack Decision")
    print("=" * 50)
    
    server = SequentialThinkingServer()
    
    scenario = "选择Web框架：需要高并发、实时数据处理、团队熟悉Python"
    print(f"Scenario: {scenario}\n")
    
    # 第1步：需求分析
    step1 = {
        "thought": "分析需求：1) 高并发处理能力；2) 实时数据处理；3) 团队技术栈是Python；4) 需要快速开发和迭代。",
        "thoughtNumber": 1,
        "totalThoughts": 5,
        "nextThoughtNeeded": True
    }
    
    result1 = server.process_thought(step1)
    print("Step 1: 需求分析")
    
    # 第2步：候选方案
    step2 = {
        "thought": "候选框架：1) Django - 功能全面，生态成熟，但可能较重；2) FastAPI - 现代异步框架，性能优秀，适合API；3) Flask - 轻量灵活，但需要自己集成很多组件。",
        "thoughtNumber": 2,
        "totalThoughts": 5,
        "nextThoughtNeeded": True
    }
    
    result2 = server.process_thought(step2)
    data2 = json.loads(result2["content"][0]["text"])
    print(f"Step 2: 候选方案")
    print(f"  Frameworks considered: Django, FastAPI, Flask")
    
    # 第3步：发现需要修订
    step3 = {
        "thought": "等等，我觉得还需要考虑Tornado，它在实时数据处理方面很强。让我重新评估。",
        "thoughtNumber": 3,
        "totalThoughts": 6,  # 调整为6步
        "nextThoughtNeeded": True,
        "isRevision": True,
        "revisesThought": 2
    }
    
    result3 = server.process_thought(step3)
    data3 = json.loads(result3["content"][0]["text"])
    print(f"Step 3: 修订分析")
    print(f"  Revised totalThoughts: {data3['totalThoughts']}")
    print(f"  Added Tornado to consideration")
    
    # 第4步：深度分析
    step4 = {
        "thought": "深度分析FastAPI：1) 基于Starlette和Pydantic，性能优秀；2) 原生支持异步，适合高并发；3) 自动API文档生成；4) 类型提示完善；5) 学习曲线平缓。",
        "thoughtNumber": 4,
        "totalThoughts": 6,
        "nextThoughtNeeded": True
    }
    
    result4 = server.process_thought(step4)
    print(f"Step 4: 深度分析FastAPI")
    
    # 第5步：创建分支探索其他方案
    step5 = {
        "thought": "分支A：如果选Django，可以利用其成熟的ORM和管理后台，快速构建MVP。",
        "thoughtNumber": 5,
        "totalThoughts": 6,
        "nextThoughtNeeded": True,
        "branchFromThought": 4,
        "branchId": "django-alternative"
    }
    
    result5 = server.process_thought(step5)
    data5 = json.loads(result5["content"][0]["text"])
    print(f"Step 5: 分支A - Django方案")
    print(f"  Branches: {data5['branches']}")
    
    # 第6步：最终决策
    step6 = {
        "thought": "\ud83c\udfc6 最终决策：选择FastAPI作为主要框架。原因：1) 优秀的异步支持满足高并发需求；2) 现代设计理念适合实时数据处理；3) 性能优异；4) 自动文档生成功能提升开发效率；5) 团队可以快速上手。",
        "thoughtNumber": 6,
        "totalThoughts": 6,
        "nextThoughtNeeded": False
    }
    
    result6 = server.process_thought(step6)
    data6 = json.loads(result6["content"][0]["text"])
    print(f"Step 6: 最终决策")
    print(f"  Decision: FastAPI")
    print(f"  Branches explored: {data6['branches']}")
    print(f"  Total history: {data6['thoughtHistoryLength']} thoughts")
    
    print("\n✅ Technology decision made using sequential thinking!\n")


def demonstrate_error_handling():
    """Example: Error handling"""
    print("⚠️  Example 3: Error Handling")
    print("=" * 50)
    
    server = SequentialThinkingServer()
    
    # 测试错误处理 - 缺少必需字段
    try:
        invalid_input = {
            "thought": "Missing required fields",
            # 缺少 thoughtNumber, totalThoughts, nextThoughtNeeded
        }
        
        # 这会在实际使用中由MCP SDK验证
        # 我们的代码会尝试使用它，如果字段缺失会导致TypeError
        result = server.process_thought(invalid_input)
        print("Invalid input handling test completed")
        
    except Exception as e:
        print(f"Expected error caught: {type(e).__name__}")
        print("✅ Error handling works correctly\n")


def main():
    """运行所有示例"""
    print("🚀 Sequential Thinking MCP Server (Python) - Examples")
    print("=" * 60)
    print()
    
    try:
        # 示例1: 数学问题
        solve_math_problem()
        
        # 示例2: 技术选型
        analyze_technology_choice()
        
        # 示例3: 错误处理
        demonstrate_error_handling()
        
        print("🎉 All examples completed successfully!")
        print()
        print("To run the full MCP server:")
        print("  uvx mcp-server-sequential-thinking")
        print("  or")
        print("  python -m sequential_thinking")
        
    except Exception as e:
        print(f"\n💥 Example failed: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)


if __name__ == "__main__":
    main()
