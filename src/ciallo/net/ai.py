"""
ciallo.net.ai | 模型调用(OpenAI-API)

一些调用大语言模型的接口实现
至于为什么我不用OpenAI SDK?因为我不会呀:3
"""

from typing import Any
#
import httpx
#
from ciallo.errors import ParameterError

class Content:
    """Messages的Content构建"""
    def __init__(self) -> None:
        ...

class Content:
    """构建Message内的Content"""

class Messages:
    """上下文管理"""
    def __init__(self) -> None:
        self._messages: list[dict[str, str|Any]] = []
    def add_resp(
        self,
        message:dict[str,str] | None = None,
        resp:dict[str,Any] | None = None,
    ) -> None:
        """
        将一个 AI调用返回结果的Message 存进上下文管理器

        message:dict[str,str] | None
            比如一个
            {'role': 'assistant', 'content': 'HTTP 是一种用于在客户端（如浏览器）和服务器之间传输信息的应用层协议。'}
        resp:dict[str,Any] | None
            将一整个如
                {
                    "id": "chatcmpl-960",
                    "object": "chat.completion",
                    "created": 1798821062,
                    "model": "igorls/gemma-4-E4B-it-heretic-GGUF:latest",
                    "system_fingerprint": "fp_ollama",
                    "choices": [
                        {
                            "index": 0,
                            "message": {
                                "role": "assistant",
                                "content": "HTTP 是一种用于在客户端（如浏览器）和服务器之间传输信息的应用层协议。"
                            },
                            "finish_reason": "stop"
                        }
                    ],
                    "usage": {
                        "prompt_tokens": 29,
                        "completion_tokens": 20,
                        "total_tokens": 49
                    }
                }
            作为输入存入上下文管理器,这能保留更多信息比如token消耗等
        以上两个参数不能都为None
        必须要有其中一个为真实输入
        如果两个都写了那会优先使用resp内的数据
        """
        if (message,resp) == (None,None):
            raise ParameterError("'message' 与 'resp' 不能均为None. 至少其一需为有效值")
        if resp:
            self._messages.append(
                {

                }
            )
    def add(
        self,
        role:str|int,
        content:str|Content,
        name:str|None = None,
        # 这里没有tool_calls,因为这是不允许的,你应该使用add_resp
        tool_call_id:str|None = None,
    ):
        """
        添加一个message
        (如果要添加请求后OpenAI返回值内模型的message因直接将resp的字典传给add_resp函数)

        --------------------------------------------------------------------------------
        role(角色)
            str
                直接传入字符串,仅允许 system,user,assistant,tool
            int
                传入数字代指本该传入的字符串
                0 system
                1 user
                2 assistant
                3 tool
        (顺带一提assistant只能添加说的话而非工具调用,这也是为什么这里没有tool_calls参数)
        --------------------------------------------------------------------------------
        content(内容 | 即便role为assistant也不能为空,因为那是你用这个的唯一目的)
            str
                直接传入字符串
            Content
                利用Content构建多模态输入最终作为数组传入请求中
        --------------------------------------------------------------------------------
        name(名字/身份 | Role: user/assistant)
            str
                传入字符串 (仅^[a-zA-Z0-9_-]+$且64字符以内)
            None
                不写,因为name绝大多数情况没有必要除非你要建群聊功能
        --------------------------------------------------------------------------------
        tool_call_id(工具请求返回ID | Role: tool)
            str
                必须照抄AI返回中的"tool_calls"内每一个字典的"id"来返回对应结果
        --------------------------------------------------------------------------------
        """
        ...
    def messages(self):
        """得到可以直接塞入请求中字典'messages'键的list"""

    
class Ai:
    """模型调用,用于异步同步流式非流式的向服务器请求"""
    def __init__(
        self,
        base_url:str = "http://localhost:11434/v1",
        path:str = "/chat/completions",
        model:str = "igorls/gemma-4-E4B-it-heretic-GGUF:latest",
        api_key:str = "None"
    ) -> None:
        self.base_url:str = base_url
        self.path:str = path
        self.api_key:str = api_key
        self.model:str = model
    
    def sync(
        self,
        # messages:Messages
    ):
        """
        同步非流式 单次发送内容
        是最简单的实现
        """
        with httpx.Client(timeout=60) as client:
            resp = client.post(
                self.base_url+self.path,
                json={
                    "model": self.model,
                    "messages": [
                        {"role": "system", "content": "你是一个简洁的助手。"},
                        {"role": "user", "content": "用一句话解释什么是 HTTP。"}
                    ],
                    "temperature": 0.7,
                    "max_tokens": 256,
                },
                headers={
                    "Authorization": f"Bearer {self.api_key}",
                    "Content-Type": "application/json",
                }
            )
            _=resp.raise_for_status()
            data = resp.json()
            print(resp)
            print(data)

if __name__ == "__main__":
    ai = Ai()
    ai.sync()