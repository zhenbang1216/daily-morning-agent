from app.main import run_daily_report

if __name__ == "__main__":
    report = run_daily_report()

    print("晨报已生成并发送成功：\n")
    print(report)