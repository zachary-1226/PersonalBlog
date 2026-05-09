#!/usr/bin/env python
"""
项目启动与管理脚本
"""
import os
import sys


def main():
    os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'ablog.settings')
    
    # 在启动 runserver 时输出个性化提示
    if len(sys.argv) > 1 and sys.argv[1] == 'runserver':
        print("\n==================================================")
        print("Zachary 的本地服务已启动，一切正常...")
        print("==================================================\n")

    try:
        from django.core.management import execute_from_command_line
    except ImportError as exc:
        raise ImportError(
            "无法导入 Django。请确保已安装 Django 并配置了正确的 PYTHONPATH 环境变量。"
        ) from exc
    execute_from_command_line(sys.argv)


if __name__ == '__main__':
    main()
