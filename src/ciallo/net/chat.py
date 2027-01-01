from typing import Any
#
import httpx
#

class Content:
    """Messages的Content构建"""
    def __init__(self) -> None:
        ...

class Messages:
    """上下文管理"""
    def __init__(self) -> None:
        self._messages: list[dict[str, str|Any]] = []
    
class Ai:
    """模型调用,用于异步同步流式非流式的向服务器请求"""
    def __init__(
        self,
        base_url:str = "http://localhost:11434/v1",
        path:str = "/chat/completions",
        api_key:str = ""
    ) -> None:
        self.base_url:str = base_url
        self.path:str = path
        self.api_key:str = api_key
    
if __name__ == "__main__":
    ...