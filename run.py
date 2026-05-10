import sys

from app.main import run_daily_report


def main():
    try:
        report = run_daily_report()
        print("\n晨报已生成并发送成功：\n")
        print(report)
    except ValueError as e:
        print(f"\n配置错误：{e}", file=sys.stderr)
        sys.exit(2)
    except Exception as e:
        print(f"\n运行失败：{e}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
