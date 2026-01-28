from dataclasses import dataclass, asdict
from typing import Optional, Dict, List
import os
import json

# 尝试导入颜色库，如果不可用则使用空实现
try:
    from colorama import init, Fore, Style
    init()
    COLORAMA_AVAILABLE = True
except ImportError:
    COLORAMA_AVAILABLE = False
    class Fore:
        YELLOW = ""
        GREEN = ""
        BLUE = ""
        RESET = ""
    class Style:
        RESET_ALL = ""


@dataclass
class ThoughtData:
    """思考数据结构"""
    thought: str
    thoughtNumber: int
    totalThoughts: int
    nextThoughtNeeded: bool
    isRevision: Optional[bool] = None
    revisesThought: Optional[int] = None
    branchFromThought: Optional[int] = None
    branchId: Optional[str] = None
    needsMoreThoughts: Optional[bool] = None


class SequentialThinkingServer:
    """顺序思考服务器核心逻辑类"""
    
    def __init__(self):
        self.thought_history: List[ThoughtData] = []
        self.branches: Dict[str, List[ThoughtData]] = {}
        self.disable_thought_logging = os.environ.get("DISABLE_THOUGHT_LOGGING", "").lower() == "true"
    
    def _format_thought(self, thought_data: ThoughtData) -> str:
        """格式化思考内容为美观的边框形式"""
        thought_number = thought_data.thoughtNumber
        total_thoughts = thought_data.totalThoughts
        thought = thought_data.thought
        is_revision = thought_data.isRevision
        revises_thought = thought_data.revisesThought
        branch_from_thought = thought_data.branchFromThought
        branch_id = thought_data.branchId
        
        # 确定前缀和上下文
        if is_revision:
            prefix = "🔄 Revision"
            context = f" (revising thought {revises_thought})"
        elif branch_from_thought:
            prefix = "🌿 Branch"
            context = f" (from thought {branch_from_thought}, ID: {branch_id})"
        else:
            prefix = "💭 Thought"
            context = ""
        
        header = f"{prefix} {thought_number}/{total_thoughts}{context}"
        border_length = max(len(header), len(thought)) + 4
        border = "─" * border_length
        
        # 构建带颜色的输出（如果可用）
        if COLORAMA_AVAILABLE:
            if is_revision:
                prefix_colored = f"{Fore.YELLOW}{prefix}{Style.RESET_ALL}"
            elif branch_from_thought:
                prefix_colored = f"{Fore.GREEN}{prefix}{Style.RESET_ALL}"
            else:
                prefix_colored = f"{Fore.BLUE}{prefix}{Style.RESET_ALL}"
            
            header_colored = f"{prefix_colored} {thought_number}/{total_thoughts}{context}"
        else:
            header_colored = header
        
        # 填充内容以对齐边框
        thought_padded = thought.ljust(border_length - 2)
        
        return f"""
┌{border}┐
│ {header_colored} │
├{border}┤
│ {thought_padded} │
└{border}┘"""
    
    def process_thought(self, input_data: Dict) -> Dict:
        """
        处理思考输入并返回结果
        
        Args:
            input_data: 包含思考数据的字典
            
        Returns:
            包含处理结果的字典
        """
        try:
            # 将输入字典转换为ThoughtData对象
            thought_data = ThoughtData(**input_data)
            
            # 调整totalThoughts如果thoughtNumber超过它
            if thought_data.thoughtNumber > thought_data.totalThoughts:
                thought_data.totalThoughts = thought_data.thoughtNumber
            
            # 添加到历史记录
            self.thought_history.append(thought_data)
            
            # 处理分支
            if thought_data.branchFromThought and thought_data.branchId:
                if thought_data.branchId not in self.branches:
                    self.branches[thought_data.branchId] = []
                self.branches[thought_data.branchId].append(thought_data)
            
            # 记录日志（如果未禁用）
            if not self.disable_thought_logging:
                formatted_thought = self._format_thought(thought_data)
                print(formatted_thought, file=os.sys.stderr)
            
            # 返回结果
            result = {
                "thoughtNumber": thought_data.thoughtNumber,
                "totalThoughts": thought_data.totalThoughts,
                "nextThoughtNeeded": thought_data.nextThoughtNeeded,
                "branches": list(self.branches.keys()),
                "thoughtHistoryLength": len(self.thought_history)
            }
            
            return {
                "content": [
                    {
                        "type": "text",
                        "text": json.dumps(result, indent=2)
                    }
                ]
            }
        except Exception as e:
            # 错误处理
            error_result = {
                "error": str(e),
                "status": "failed"
            }
            
            return {
                "content": [
                    {
                        "type": "text",
                        "text": json.dumps(error_result, indent=2)
                    }
                ],
                "isError": True
            }
