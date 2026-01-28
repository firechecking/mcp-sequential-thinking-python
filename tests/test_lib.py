"""
Tests for sequential thinking server library
"""

import pytest
import os
import json
from sequential_thinking.lib import SequentialThinkingServer, ThoughtData


class TestSequentialThinkingServer:
    """测试 SequentialThinkingServer 类"""
    
    @pytest.fixture
    def server(self):
        """创建测试服务器实例"""
        # 禁用日志记录
        os.environ["DISABLE_THOUGHT_LOGGING"] = "true"
        return SequentialThinkingServer()
    
    @pytest.fixture
    def server_with_logging(self):
        """创建启用日志的服务器实例"""
        # 启用日志记录
        if "DISABLE_THOUGHT_LOGGING" in os.environ:
            del os.environ["DISABLE_THOUGHT_LOGGING"]
        return SequentialThinkingServer()
    
    def test_accept_valid_basic_thought(self, server):
        """测试接受有效的基本思考"""
        input_data = {
            "thought": "This is my first thought",
            "thoughtNumber": 1,
            "totalThoughts": 3,
            "nextThoughtNeeded": True
        }
        
        result = server.process_thought(input_data)
        assert result.get("isError") is None
        
        data = json.loads(result["content"][0]["text"])
        assert data["thoughtNumber"] == 1
        assert data["totalThoughts"] == 3
        assert data["nextThoughtNeeded"] is True
        assert data["thoughtHistoryLength"] == 1
    
    def test_accept_thought_with_optional_fields(self, server):
        """测试接受带可选字段的思考"""
        input_data = {
            "thought": "Revising my earlier idea",
            "thoughtNumber": 2,
            "totalThoughts": 3,
            "nextThoughtNeeded": True,
            "isRevision": True,
            "revisesThought": 1,
            "needsMoreThoughts": False
        }
        
        result = server.process_thought(input_data)
        assert result.get("isError") is None
        
        data = json.loads(result["content"][0]["text"])
        assert data["thoughtNumber"] == 2
        assert data["thoughtHistoryLength"] == 1
    
    def test_track_multiple_thoughts_in_history(self, server):
        """测试在历史记录中跟踪多个思考"""
        input1 = {
            "thought": "First thought",
            "thoughtNumber": 1,
            "totalThoughts": 3,
            "nextThoughtNeeded": True
        }
        
        input2 = {
            "thought": "Second thought",
            "thoughtNumber": 2,
            "totalThoughts": 3,
            "nextThoughtNeeded": True
        }
        
        input3 = {
            "thought": "Final thought",
            "thoughtNumber": 3,
            "totalThoughts": 3,
            "nextThoughtNeeded": False
        }
        
        server.process_thought(input1)
        server.process_thought(input2)
        result = server.process_thought(input3)
        
        data = json.loads(result["content"][0]["text"])
        assert data["thoughtHistoryLength"] == 3
        assert data["nextThoughtNeeded"] is False
    
    def test_auto_adjust_totalThoughts_if_thoughtNumber_exceeds_it(self, server):
        """测试当thoughtNumber超过totalThoughts时自动调整"""
        input_data = {
            "thought": "Thought 5",
            "thoughtNumber": 5,
            "totalThoughts": 3,
            "nextThoughtNeeded": True
        }
        
        result = server.process_thought(input_data)
        data = json.loads(result["content"][0]["text"])
        
        assert data["totalThoughts"] == 5
    
    def test_track_branches_correctly(self, server):
        """测试正确跟踪分支"""
        input1 = {
            "thought": "Main thought",
            "thoughtNumber": 1,
            "totalThoughts": 3,
            "nextThoughtNeeded": True
        }
        
        input2 = {
            "thought": "Branch A thought",
            "thoughtNumber": 2,
            "totalThoughts": 3,
            "nextThoughtNeeded": True,
            "branchFromThought": 1,
            "branchId": "branch-a"
        }
        
        input3 = {
            "thought": "Branch B thought",
            "thoughtNumber": 2,
            "totalThoughts": 3,
            "nextThoughtNeeded": False,
            "branchFromThought": 1,
            "branchId": "branch-b"
        }
        
        server.process_thought(input1)
        server.process_thought(input2)
        result = server.process_thought(input3)
        
        data = json.loads(result["content"][0]["text"])
        assert "branch-a" in data["branches"]
        assert "branch-b" in data["branches"]
        assert len(data["branches"]) == 2
        assert data["thoughtHistoryLength"] == 3
    
    def test_allow_multiple_thoughts_in_same_branch(self, server):
        """测试在同一分支中允许多个思考"""
        input1 = {
            "thought": "Branch thought 1",
            "thoughtNumber": 1,
            "totalThoughts": 2,
            "nextThoughtNeeded": True,
            "branchFromThought": 1,
            "branchId": "branch-a"
        }
        
        input2 = {
            "thought": "Branch thought 2",
            "thoughtNumber": 2,
            "totalThoughts": 2,
            "nextThoughtNeeded": False,
            "branchFromThought": 1,
            "branchId": "branch-a"
        }
        
        server.process_thought(input1)
        result = server.process_thought(input2)
        
        data = json.loads(result["content"][0]["text"])
        assert "branch-a" in data["branches"]
        assert len(data["branches"]) == 1
    
    def test_handle_very_long_thought_strings(self, server):
        """测试处理非常长的思考字符串"""
        input_data = {
            "thought": "a" * 10000,
            "thoughtNumber": 1,
            "totalThoughts": 1,
            "nextThoughtNeeded": False
        }
        
        result = server.process_thought(input_data)
        assert result.get("isError") is None
    
    def test_handle_thoughtNumber_1_totalThoughts_1(self, server):
        """测试处理thoughtNumber=1且totalThoughts=1的情况"""
        input_data = {
            "thought": "Only thought",
            "thoughtNumber": 1,
            "totalThoughts": 1,
            "nextThoughtNeeded": False
        }
        
        result = server.process_thought(input_data)
        assert result.get("isError") is None
        
        data = json.loads(result["content"][0]["text"])
        assert data["thoughtNumber"] == 1
        assert data["totalThoughts"] == 1
    
    def test_handle_nextThoughtNeeded_false(self, server):
        """测试处理nextThoughtNeeded=false的情况"""
        input_data = {
            "thought": "Final thought",
            "thoughtNumber": 3,
            "totalThoughts": 3,
            "nextThoughtNeeded": False
        }
        
        result = server.process_thought(input_data)
        data = json.loads(result["content"][0]["text"])
        
        assert data["nextThoughtNeeded"] is False
    
    def test_return_correct_response_structure_on_success(self, server):
        """测试成功时返回正确的响应结构"""
        input_data = {
            "thought": "Test thought",
            "thoughtNumber": 1,
            "totalThoughts": 1,
            "nextThoughtNeeded": False
        }
        
        result = server.process_thought(input_data)
        
        assert "content" in result
        assert isinstance(result["content"], list)
        assert len(result["content"]) == 1
        
        content_item = result["content"][0]
        assert "type" in content_item
        assert "text" in content_item
    
    def test_return_valid_json_in_response(self, server):
        """测试响应中包含有效的JSON"""
        input_data = {
            "thought": "Test thought",
            "thoughtNumber": 1,
            "totalThoughts": 1,
            "nextThoughtNeeded": False
        }
        
        result = server.process_thought(input_data)
        
        # 应该能成功解析JSON而不抛出异常
        json_data = json.loads(result["content"][0]["text"])
        assert isinstance(json_data, dict)
    
    def test_format_and_log_regular_thoughts(self, server_with_logging):
        """测试格式化和记录常规思考"""
        input_data = {
            "thought": "Test thought with logging",
            "thoughtNumber": 1,
            "totalThoughts": 3,
            "nextThoughtNeeded": True
        }
        
        result = server_with_logging.process_thought(input_data)
        assert result.get("isError") is None
    
    def test_format_and_log_revision_thoughts(self, server_with_logging):
        """测试格式化和记录修订思考"""
        input_data = {
            "thought": "Revised thought",
            "thoughtNumber": 2,
            "totalThoughts": 3,
            "nextThoughtNeeded": True,
            "isRevision": True,
            "revisesThought": 1
        }
        
        result = server_with_logging.process_thought(input_data)
        assert result.get("isError") is None
    
    def test_format_and_log_branch_thoughts(self, server_with_logging):
        """测试格式化和记录分支思考"""
        input_data = {
            "thought": "Branch thought",
            "thoughtNumber": 2,
            "totalThoughts": 3,
            "nextThoughtNeeded": False,
            "branchFromThought": 1,
            "branchId": "branch-a"
        }
        
        result = server_with_logging.process_thought(input_data)
        assert result.get("isError") is None


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
