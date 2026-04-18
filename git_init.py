import os
import subprocess
import time

def run_cmd(cmd):
    res = subprocess.run(cmd, shell=True, capture_output=True, text=True, encoding='utf-8', errors='ignore')
    return res.stdout.strip(), res.stderr.strip(), res.returncode

def main():
    base_dir = os.path.dirname(os.path.abspath(__file__))
    os.chdir(base_dir)
    
    git_dir = os.path.join(base_dir, '.git')
    log_file = os.path.join(base_dir, '.save_history.log')
    old_txt = os.path.join(base_dir, '.save_history.txt')

    print("="*40)
    print(" [1/3] 清理旧环境...")
    
    # 🔨 使用 CMD 原生命令强制删除，比 Python shutil 更可靠
    if os.path.exists(git_dir):
        print("      发现旧 .git，强制删除中...")
        for attempt in range(3):
            # 方法1: rmdir /s /q 强制删除
            subprocess.run(f'rmdir /s /q "{git_dir}"', shell=True, capture_output=True)
            time.sleep(0.5)
            
            # 方法2: 如果还有残留，用 del 命令清理
            subprocess.run(f'del /s /q "{git_dir}\\*"', shell=True, capture_output=True)
            time.sleep(0.5)
            
            if not os.path.exists(git_dir):
                print("      ✅ 旧仓库已清除")
                break
        else:
            print("      ⚠ 删除失败，请关闭占用该目录的程序：")
            print("         - 关闭当前 CMD 窗口（如果正停在此目录）")
            print("         - 关闭 VSCode / 资源管理器 / 其他终端")
            print("      然后重新运行本脚本。")
            input("\n按回车退出...")
            return
    else:
        print("      ℹ 未发现旧仓库")

    # 清理日志
    for f in [log_file, old_txt]:
        if os.path.exists(f):
            os.remove(f)
    print("      ✅ 旧日志已清除")

    print("\n [2/3] 初始化新仓库...")
    out, err, code = run_cmd("git init")
    if code != 0:
        print(f"      ❌ 初始化失败：{err}")
        input("按回车退出..."); return
    print("      ✅ 仓库创建成功")

    print("\n [3/3] 提交初始状态...")
    run_cmd("git add .")
    out, err, code = run_cmd('git commit -m "Initial Commit"')
    if code != 0:
        print(f"      ❌ 提交失败：{err}")
        input("按回车退出..."); return
    print("      ✅ 初始提交完成")

    print("\n 🎉 初始化完成！随时可以开始存档。")
    input("按回车退出...")

if __name__ == "__main__":
    main()
