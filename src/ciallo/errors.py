"""
ciallo.errors | 自定错误
"""

class CialloError(Exception):
    """Ciallo应用自定的Error基类"""

class UnearthlyError(CialloError):
    """荒谬不合理的错误 逻辑上不应该发生的或认为不该发生的 发生了也无从处理的"""
# |
class EnvironmentError(UnearthlyError):
    """环境错误 | 比如缺少一般情况下一定存在的环境变量等"""

class UnknownPlatformError(CialloError):
    """未知的平台 | sys.platform 不在 SUPPORTED_PLATFORMS 之内"""

class ConfigError(CialloError):
    """配置文件损坏 无法读取配置(文件存在但无法读取配置)"""
    """
    在最开始的时候并未打算搞ConfigError而是发现配置损坏就用默认配置完整覆盖
    但那是Morey服务器的早期做法,作为一个软件配置文件会重要的要命
    直接覆盖会让用户辛辛苦苦配置的文件直接重来
    所以目前的做法是提示用默认配置对照现在损坏的配置进行手动修复
    之后可能会改成自动将缺失损坏的键补全
    """

class MessagesError(CialloError):
    """Messages上下文管理器错误"""
# |
class ParameterError(MessagesError):
    """参数上的错误"""