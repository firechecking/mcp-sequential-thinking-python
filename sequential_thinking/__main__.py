#!/usr/bin/env python3
"""
Sequential Thinking MCP Server - Main Entry Point

This is the main entry point for the sequential thinking MCP server.
It provides a tool for dynamic and reflective problem-solving through a structured thinking process.
"""

import asyncio
import json
import os
from typing import Any, Dict

from mcp.server import Server
from mcp.server.stdio import stdio_server
import mcp.types as types

from .lib import SequentialThinkingServer, ThoughtData


# 创建服务器实例
server = Server("sequential-thinking-server")

# 创建思考服务器实例
thinking_server = SequentialThinkingServer()


@server.list_tools()
async def handle_list_tools() -> list[types.Tool]:
    """列出可用的工具"""
    return [
        types.Tool(
            name="sequentialthinking",
            description="""A detailed tool for dynamic and reflective problem-solving through thoughts.
This tool helps analyze problems through a flexible thinking process that can adapt and evolve.
Each thought can build on, question, or revise previous insights as understanding deepens.

When to use this tool:
- Breaking down complex problems into steps
- Planning and design with room for revision
- Analysis that might need course correction
- Problems where the full scope might not be clear initially
- Problems that require a multi-step solution
- Tasks that need to maintain context over multiple steps
- Situations where irrelevant information needs to be filtered out

Key features:
- You can adjust total_thoughts up or down as you progress
- You can question or revise previous thoughts
- You can add more thoughts even after reaching what seemed like the end
- You can express uncertainty and explore alternative approaches
- Not every thought needs to build linearly - you can branch or backtrack
- Generates a solution hypothesis
- Verifies the hypothesis based on the Chain of Thought steps
- Repeats the process until satisfied
- Provides a correct answer

Parameters explained:
- thought: Your current thinking step, which can include:
  * Regular analytical steps
  * Revisions of previous thoughts
  * Questions about previous decisions
  * Realizations about needing more analysis
  * Changes in approach
  * Hypothesis generation
  * Hypothesis verification
- nextThoughtNeeded: True if you need more thinking, even if at what seemed like the end
- thoughtNumber: Current number in sequence (can go beyond initial total if needed)
- totalThoughts: Current estimate of thoughts needed (can be adjusted up/down)
- isRevision: A boolean indicating if this thought revises previous thinking
- revisesThought: If is_revision is true, which thought number is being reconsidered
- branchFromThought: If branching, which thought number is the branching point
- branchId: Identifier for the current branch (if any)
- needsMoreThoughts: If reaching end but realizing more thoughts needed

You should:
1. Start with an initial estimate of needed thoughts, but be ready to adjust
2. Feel free to question or revise previous thoughts
3. Don't hesitate to add more thoughts if needed, even at the "end"
4. Express uncertainty when present
5. Mark thoughts that revise previous thinking or branch into new paths
6. Ignore information that is irrelevant to the current step
7. Generate a solution hypothesis when appropriate
8. Verify the hypothesis based on the Chain of Thought steps
9. Repeat the process until satisfied with the solution
10. Provide a single, ideally correct answer as the final output
11. Only set nextThoughtNeeded to false when truly done and a satisfactory answer is reached""",
            inputSchema={
                "type": "object",
                "properties": {
                    "thought": {
                        "type": "string",
                        "description": "Your current thinking step"
                    },
                    "nextThoughtNeeded": {
                        "type": "boolean",
                        "description": "Whether another thought step is needed"
                    },
                    "thoughtNumber": {
                        "type": "integer",
                        "minimum": 1,
                        "description": "Current thought number (numeric value, e.g., 1, 2, 3)"
                    },
                    "totalThoughts": {
                        "type": "integer",
                        "minimum": 1,
                        "description": "Estimated total thoughts needed (numeric value, e.g., 5, 10)"
                    },
                    "isRevision": {
                        "type": "boolean",
                        "description": "Whether this revises previous thinking"
                    },
                    "revisesThought": {
                        "type": "integer",
                        "minimum": 1,
                        "description": "Which thought is being reconsidered"
                    },
                    "branchFromThought": {
                        "type": "integer",
                        "minimum": 1,
                        "description": "Branching point thought number"
                    },
                    "branchId": {
                        "type": "string",
                        "description": "Branch identifier"
                    },
                    "needsMoreThoughts": {
                        "type": "boolean",
                        "description": "If more thoughts are needed"
                    }
                },
                "required": ["thought", "nextThoughtNeeded", "thoughtNumber", "totalThoughts"]
            }
        )
    ]


@server.call_tool()
async def handle_call_tool(name: str, arguments: Dict[str, Any]) -> list[types.TextContent]:
    """处理工具调用"""
    if name != "sequentialthinking":
        raise ValueError(f"Unknown tool: {name}")
    
    # 处理思考
    result = thinking_server.process_thought(arguments)
    
    if result.get("isError"):
        # 如果有错误，返回错误信息
        error_text = result["content"][0]["text"]
        return [types.TextContent(type="text", text=error_text)]
    
    # 解析JSON响应以获取结构化内容
    parsed_content = json.loads(result["content"][0]["text"])
    
    # 返回结果
    return [
        types.TextContent(
            type="text",
            text=json.dumps(parsed_content, indent=2)
        )
    ]


async def run_server():
    """运行服务器"""
    print("Sequential Thinking MCP Server running on stdio", file=os.sys.stderr)
    
    # 使用stdio服务器运行
    async with stdio_server(server) as streams:
        await server.run(
            streams[0],
            streams[1],
            server.create_initialization_options()
        )


def main():
    """主入口函数"""
    try:
        asyncio.run(run_server())
    except Exception as e:
        print(f"Fatal error running server: {e}", file=os.sys.stderr)
        os.sys.exit(1)


if __name__ == "__main__":
    main()
