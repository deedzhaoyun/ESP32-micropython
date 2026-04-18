import os
import subprocess
from datetime import datetime

def run_cmd(cmd):
    res = subprocess.run(cmd, shell=True, capture_output=True, text=True, encoding='utf-8', errors='ignore')
    return res.stdout.strip(), res.stderr.strip(), res.returncode

def main():
    base_dir = os.path.dirname(os.path.abspath(__file__))
    os.chdir(base_dir)
    log_file = os.path.join(base_dir, '.save_history.log')  # ✅ 改为 .log 后缀

    print("="*42)
    print(" 📦 Git 单线版本管理器")
    print("="*42)
    print("  [1] 💾 存档 (Save)")
    print("  [2] 📜 读档 (Load)")
    print("  [3] ❌ 退出")
    print("-" * 42)

    choice = input(" 👉 请选择操作 (1/2/3): ").strip()

    if choice == '1':
        print("\n [💾 存档模式]")
        desc = input(" 输入描述 (直接回车使用默认): ").strip()
        if not desc:
            desc = f"Auto-Save {datetime.now().strftime('%H:%M:%S')}"

        # 🔑 核心：强制写入日志，确保 Git 永远有内容可提交
        ts = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
        with open(log_file, "a", encoding="utf-8") as f:
            f.write(f"[{ts}] {desc}\n")

        print(f" 📝 描述: {desc}")
        print(" ⏳ 正在提交...")
        run_cmd("git add .")
        out, err, code = run_cmd(f'git commit -m "{desc}"')
        
        if code == 0:
            h = run_cmd("git rev-parse --short HEAD")[0]
            print(f" ✅ 存档成功: [{h}] {desc}")
        else:
            print(f" ❌ 提交失败: {err}")

    elif choice == '2':
        print("\n [📜 读档模式]")
        # 🛠️ 修复：使用 --oneline 替代单引号格式，完美兼容 Windows CMD
        out, err, code = run_cmd("git log --oneline")
        
        if not out or code != 0:
            print(" ❌ 暂无存档记录。请先执行一次存档。")
            if err: print(f"    调试信息：{err}")
        else:
            lines = [l for l in out.split('\n') if l.strip()]
            print(f" 📂 共 {len(lines)} 个存档点:")
            print("-" * 42)
            for i, line in enumerate(lines, 1):
                parts = line.split(' ', 1)
                h = parts[0]
                msg = parts[1] if len(parts) > 1 else "无描述"
                print(f"  [{i:2}] {msg}  (ID: {h})")
            print("-" * 42)

            sel = input(" 👉 输入编号回退 (或 q 取消): ").strip().lower()
            if sel != 'q':
                try:
                    idx = int(sel) - 1
                    if 0 <= idx < len(lines):
                        target_hash = lines[idx].split()[0]
                        target_msg = lines[idx].split(' ', 1)[1]
                        print(f"\n ⏳ 正在回退至：{target_msg}...")
                        _, err, code = run_cmd(f"git reset --hard {target_hash}")
                        if code == 0:
                            print(" ✅ 回退成功！工作区已恢复。")
                        else:
                            print(f" ❌ 回退失败：{err}")
                    else:
                        print(" ❌ 编号超出范围。")
                except ValueError:
                    print(" ❌ 请输入有效数字。")

    elif choice == '3':
        print(" 👋 已退出。")
        return
    else:
        print(" ❌ 无效选项。")

    input("\n按回车键关闭窗口...")

if __name__ == "__main__":
    main()
