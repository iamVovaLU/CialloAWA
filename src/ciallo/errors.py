"""
ciallo.errors | 自定错误
"""

class CialloError(Exception):
    """Ciallo应用自定的Error基类"""

class UnknownPlatformError(CialloError):
    """未知的平台 | sys.platform 不在 SUPPORTED_PLATFORMS 之内"""

class EnvironmentError(CialloError):
    """环境错误 | 比如缺少一般情况下一定存在的环境变量等"""

class ConfigError(CialloError):
    """配置文件损坏 无法读取配置(文件存在但无法读取配置)"""
    """
    在最开始的时候并未打算搞ConfigError而是发现配置损坏就用默认配置完整覆盖
    但那是Morey服务器的早期做法,作为一个软件配置文件会重要的要命
    直接覆盖会让用户辛辛苦苦配置的文件直接重来
    所以目前的做法是提示用默认配置对照现在损坏的配置进行手动修复
    之后可能会改成自动将缺失损坏的键补全
    """