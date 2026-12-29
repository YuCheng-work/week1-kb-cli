"""Week 1 自测脚本。

用法：
    python selfcheck.py day1      # Day 1：环境 + hello.py + practice.py + Git
    python selfcheck.py project   # Week 1 小项目：运行单元测试
    python selfcheck.py all       # 全部

脚本只做检查，不修改你的代码。
"""

from __future__ import annotations

import os
import py_compile
import shutil
import subprocess
import sys
from pathlib import Path

BASE = Path(__file__).resolve().parent


def configure_stdout() -> None:
    if hasattr(sys.stdout, "reconfigure"):
        try:
            sys.stdout.reconfigure(encoding="utf-8")
        except Exception:
            pass


def info(message: str) -> None:
    print(f"[信息] {message}")


def ok(message: str) -> None:
    print(f"[通过] {message}")


def fail(message: str) -> None:
    print(f"[未通过] {message}")


def run_command(args: list[str], cwd: Path = BASE) -> subprocess.CompletedProcess:
    env = os.environ.copy()
    env["PYTHONIOENCODING"] = "utf-8"
    return subprocess.run(
        args,
        cwd=cwd,
        env=env,
        capture_output=True,
        text=True,
        encoding="utf-8",
        errors="replace",
    )


def check_day1() -> bool:
    print("\n===== Day 1 自测 =====")
    passed = True

    if sys.version_info >= (3, 10):
        ok(f"Python 版本：{sys.version.split()[0]}")
    else:
        fail("Python 版本低于 3.10，请安装 Python 3.10 或更高版本。")
        passed = False

    hello = BASE / "day1" / "hello.py"
    practice = BASE / "day1" / "practice.py"

    if not hello.exists():
        fail("缺少 day1/hello.py：请按计划亲手创建并运行它。")
        passed = False
    else:
        result = run_command([sys.executable, str(hello)])
        if result.returncode != 0:
            fail(f"运行 day1/hello.py 失败：\n{result.stderr.strip()}")
            passed = False
        elif "你好" not in result.stdout or "2027" not in result.stdout:
            fail("hello.py 运行了，但输出里没有“你好”和“2027”，请检查输出语句。")
            passed = False
        else:
            ok("day1/hello.py 可以运行，输出包含“你好”和“2027”。")

    if not practice.exists():
        fail("缺少 day1/practice.py：请按计划亲手创建它。")
        passed = False
    else:
        try:
            py_compile.compile(str(practice), doraise=True)
            ok("day1/practice.py 语法检查通过（请再手动运行一次并输入数据）。")
        except py_compile.PyCompileError as exc:
            fail(f"day1/practice.py 有语法错误：\n{exc}")
            passed = False

    if shutil.which("git") is None:
        fail("没有找到 git 命令：请先安装 Git for Windows，并重新打开终端。")
        passed = False
    else:
        ok("git 命令可用。")
        if not (BASE / ".git").exists():
            fail("当前文件夹还没有 git init，或你不在仓库根目录运行自测。")
            passed = False
        else:
            result = run_command(["git", "log", "--oneline", "-1"])
            if result.returncode != 0:
                fail("仓库还没有提交记录：请先 git add . 然后 git commit。")
                passed = False
            else:
                ok(f"最近一次提交：{result.stdout.strip()}")

    print("\nDay 1 结论：", "全部通过" if passed else "还有未通过项，按上面提示修正后再运行。")
    return passed


def check_project() -> bool:
    print("\n===== Week 1 小项目自测 =====")
    tests_dir = BASE / "week1_project" / "tests"
    result = run_command(
        [sys.executable, "-m", "unittest", "discover", "-s", str(tests_dir), "-v"]
    )
    print(result.stdout.strip())
    if result.stderr.strip():
        print(result.stderr.strip())
    passed = result.returncode == 0
    if passed:
        ok("Week 1 小项目单元测试全部通过。")
    else:
        fail("单元测试未全部通过：先读最上面第一条失败信息，再修改对应函数。")
    return passed


def main() -> int:
    configure_stdout()
    mode = sys.argv[1].lower() if len(sys.argv) > 1 else "all"
    if mode not in {"day1", "project", "all"}:
        print("用法：python selfcheck.py day1|project|all")
        return 2

    results: list[bool] = []
    if mode in {"day1", "all"}:
        results.append(check_day1())
    if mode in {"project", "all"}:
        results.append(check_project())

    success = all(results)
    print("\n总结果：", "通过" if success else "未通过")
    return 0 if success else 1


if __name__ == "__main__":
    raise SystemExit(main())
