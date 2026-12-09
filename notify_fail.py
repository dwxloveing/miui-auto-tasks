"""
签到失败推送脚本：在 GitHub Actions 失败时把日志推送到手机。
通过环境变量 PUSH_CONFIG (JSON) 读取 onepush 渠道配置，避免明文进仓库。
用法: python notify_fail.py "消息内容"
"""
import json
import os
import sys

from onepush import notify


def main():
    cfg_raw = os.getenv("PUSH_CONFIG", "")
    message = sys.argv[1] if len(sys.argv) > 1 else "MIUI 自动签到失败"
    if not cfg_raw:
        print("未配置 PUSH_CONFIG，跳过推送")
        return

    cfg = json.loads(cfg_raw)
    notifier = cfg.get("notifier")
    params = cfg.get("params") or {}
    if not notifier:
        print("PUSH_CONFIG 缺少 notifier，跳过推送")
        return

    resp = notify(notifier, content=message, **params)
    print(f"推送结果 ({notifier}):", resp.status_code if resp else "无响应")


if __name__ == "__main__":
    main()
