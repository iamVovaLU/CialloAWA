"""
ciallo.context | 上下文

统一存放一些获取一次就会一直使用的东西(非必须实时获取的)
比如常量/获取的环境变量/...
以及一些其他脚本不容易获取到的东西

!.约定
---
这里的东西获取后便不被其他任何脚本改变
默认值为None的值会被其他脚本覆盖一次后不再改变且这里会注明是哪个脚本
"""

#
from pathlib import Path
import os
#
from ciallo.errors import EnvironmentError,UnearthlyError

# ---- 环境变量 | 仅用于context内的处理,不应该被其他模块引用
env_local_appdata: str | None = os.environ.get("LOCALAPPDATA")

# ---- 常量
SUPPORTED_PLATFORMS: tuple[str,...] = ("linux", "win32") # 支持的平台
    # 因为我没有Mac自然做不了Mac适配,我不能保证这可用
    # 于此同时反常理的是Linux是第一支持梯队,其次是Windows
    # 因为我在早些时间差不多10多个月前吧我就从Windows转头开始用Linux
    # 全家唯一还在用windows就是我父母,所以windows的支持基本都依赖父母的两台电脑
    # 即便要用Python写其他的支持基本

# ---- CONTEXT
class Paths:
    """
    路径
    (仅存放文件夹目录)
    """# 因为仅存放文件夹目录那我就不分Folder和File类组了

    here: Path = Path(__file__).resolve().parent # 所在目录 | 该目录应为'src/ciallo'

    if os.name == "nt":
            if not env_local_appdata:
                raise EnvironmentError("'LOCALAPPDATA'环境变量并不存在:/...这简直太扯淡了")
            appdata: Path = Path(env_local_appdata)
    elif os.name == "posix":
        appdata = Path.home() / ".ciallo"
    else:
        raise UnearthlyError("什么叫做他妈的仅支持SUPPORTED_PLATFORMS内平台os.name却不是nt和posix!? 在他吗的逗我吗")
    # |
    config: Path = appdata / "config"