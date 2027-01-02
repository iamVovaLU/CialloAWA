# Ciallo～(∠・ω< )⌒★!
[![github](https://img.shields.io/badge/Github-CialloAWA-000000?logo=github)](https://github.com/iamVovaLU/CialloAWA)
![Python](https://img.shields.io/badge/Python-3776AB?logo=python&logoColor=white)
![License](https://img.shields.io/badge/License-MIT-green)  
![Linux](https://img.shields.io/badge/Linux-FCC624?logo=linux&logoColor=white&style=flat-square)
![Windows](https://img.shields.io/badge/Windows-0078D6?logo=windows&logoColor=white&style=flat-square)
```
/\_/\___
|OwO|  |~Myau
|/^|/‾‾/
```

# **目前项目还在开发,以下所有README内容均为目标而非已实现的功能，但因为是自用项目我下面写的所有东西都是我所需要的，所以迟早都会写出来**

'CialloAWA'

一个用Python开发的使用OpenAI-API接口的AI聊天客户端>:3
没有任何遥测无任何追踪器的MIT开源小项目

OpenAI-API意味着什么? 意味着您可以使用任何支持OpenAI API接口的AI如几乎所有的本地模型与线上模型

简述
---
- 类似本地'星野'/'猫箱'软件的软件,但是功能更多也更隐私
- TUI(Textual)/CIL(RICH) 界面的聊天软件(未来可能写GUI or WebGUI)
- 终端   - 意味着您可以打开SSH服务使用如安卓的Haven连接来远程使用
- MIT开源   - (这么有趣的东西肯定得无私的发出来嘛OwO)
- 完全没有任何聊天限制   - (线上模型具体看服务商,本地模型选得好就没问题)
- 完全离线隐私   - (前提使用本地AI,但是这个程序本身不会上传任何东西到奇怪的服务器等O.o,完全存储在本地) 
- 大量自定义  - 大量自定义和配置表和角色设定功能
- 支持从 `SillyTavern` 的 PNG/JSON 角色卡转为 AWA-Card 导入进 CialloAWA *(不会完全支持)*
- 记忆(让每个角色长时间的记住你)
    - **向量化记忆库**(向量|依赖文本嵌入模型)
    - **睡眠记忆**(文本|依赖大语言模型做整理和摘要)
- 世界书(正则匹配)   - 支持庞大世界观
- 每个角色独立会话独立记忆独立配置   - 角色不串记忆不串配置
- (!Net)CiaoAWA匿名角色库   - 详细请往下翻
- ...

如果您使用本地AI模型,那么这个软件可以说是
**一个完全属于你自己的一个私密/免费/可自定义/可离线/终端的 AI 角色聊天室**
多么具有吸引力😋
毕竟没人愿意在星野上提心吊胆的暴露自己的隐私的聊天内容吧,还要担心内容审核,哪怕仅仅只是可能性🤔毕竟我也好几年没用星野了不知道现在咋样了

使用
---
在您的电脑上执行
- PIP (推荐)
    安装```pip install CialloAWA```
    - `ciallo`/`ciallo --tui`
        (TUI,完整的聊天和设置配置,第一次使用要用TUI模式进行设置)
    - `ciallo --cli`
        (CLI | 可以更流畅的聊天但操作繁琐功能少 仅在SSH等受限环境下更为推荐)

- UV
    - `uvx --from CialloAWA ciallo`/`uvx --from CialloAWA ciallo --tui`
        (TUI | 完整的聊天和设置配置,第一次使用要用TUI模式进行设置)
    - `uvx --from CialloAWA ciallo --cli`
        (CLI | 可以更流畅的聊天但操作繁琐功能少 仅在SSH等受限环境下更为推荐)

关于
---
- CiaoAWA角色库
    这是一个
    - **没有任何审查**
    - **加密匿名-无需登录**
    - **基于PoW**
    - **我们不记录IP**
    - **自由下载上传查看**
    角色库服务
    这是可选的 当然您也可以连接第三方服务器
    您可以自由的将自己编写的有趣的垃圾的或优质的AWA-Card上传或查看下载导入别人的
    作为服务端我们没有任何权利您也没有任何义务让我们知道您的身份

依赖项
---
- httpx
    - MCP功能/CiaoAWA服务/OpenAI-API调用/爬虫
- aiofiles
    - 用于异步文件读写
- cryptography
    - 用于加密和加密原语
- loguru
    - 日志
- msgpack
    - 数据存储/本地
- rich
    - CLI 界面
- textual
    - TUI 界面
- tomlkit
    - 用户配置
- xxhash
    - 索引等
- zstandard
    - 压缩
- numpy
    - 向量化求余弦(相似度对比的基础)等
- beautifulsoup4+lxml
    - 爬虫解析,比如tools.web接口进行爬虫解析为AI返回整理后的搜索结果
- picows
    - Websocket服务器
    - Client:连接CiaoAWA服务
    - Server:未来的客户端API(利用手机上第三方客户端连接该电脑上客户端的Websocket服务接口)

(
    如果想要搞本地AI模型建议使用*igorls/gemma-4-E4B-it-heretic-GGUF (较平衡,实测可在GTX1070几乎流畅使用)* 或 更好的模型 或 解除限制的模型 使用
    *_⚠️:这个模型是个人在用的比较好用且门槛低的模型,但并不是最优解,该模型或许并不适合您的需求_*
    向量化模型则推荐*qwen3-embedding:0.6b*算是我一个比较常用的向量化模型了,挺够用的
)

