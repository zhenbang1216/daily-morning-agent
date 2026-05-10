import time
import random
import functools
import logging


def retry(max_attempts=3, base_delay=1, backoff=2, exceptions=(Exception,)):
    """指数退避重试装饰器"""

    def decorator(func):
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            last_exception = None
            for attempt in range(max_attempts):
                try:
                    return func(*args, **kwargs)
                except exceptions as e:
                    last_exception = e
                    if attempt < max_attempts - 1:
                        delay = base_delay * (backoff ** attempt) + random.uniform(0, 1)
                        logger = logging.getLogger("daily_agent")
                        logger.warning(
                            "%s 第%d次尝试失败: %s，%.1f秒后重试",
                            func.__name__, attempt + 1, e, delay,
                        )
                        time.sleep(delay)
            raise last_exception

        return wrapper

    return decorator
