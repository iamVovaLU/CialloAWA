# 关于NORM.md
这里面用于明文化写出我的一些开发习惯
这些习惯很大程度上并不符合传统开发规范
我之所以写出来也只是我太booooorrrringg..了
与此同时这意味着我压根没打算遵守任何东西>:]


模块导入
---
每个代码.py文件开头都有模块导入

打比方
```Python
from textual.widget import Widget
#
from pathlib import Path
import os
#
from ciallo.errors import EnvironmentError
```

其按照我个人的习惯有以下优先级

(1) 标准库/第三方库导入(用于构建代码) | 几乎必定存在
```Python
from pathlib import Path
import os
```

(2) 从我自己写的代码导入
```Python
from ciallo.errors import EnvironmentError
```

(3) 各种导入,但目的是补全类型注解,除非优先级1已经存在这里不会重复导入
```Python
from textual.widget import Widget
```

(1)被视为最中间也最容易看出来是标准库导入,他的 上面就是优先(3) 下面就是优先(2)


奇怪的注释
---
你或许会看到很多奇奇怪怪的注释
毕竟这不是规范的项目而是个人无聊找事干开发的东西
一些注释可能代表我的心情或是一些彩蛋和致敬
谁在乎呢 我没有删除这些东西的想法

我相信没人会看和用我的代码,
我的项目绝大情况下是我自用顺便开源出来的.
毕竟我的项目会是什么好项目呢 >:3


包文档
---
每个代码.py文件的开头都有类似
打比方
```Python
"""
ciallo.context | 上下文

...
"""
```
类似的多行字符串
其中
'ciallo.context'是完整包路径用'|'分隔后面写中文名来粗略表达用途(名字)
下面空一行开始详细写这个文件内代码的描述和用途等或者压根就只有名字不写详解