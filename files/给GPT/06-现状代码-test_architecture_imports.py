"""P2-1 整包 import 方向自动化测试（R3 §2.2 硬规则）。

遍历 agent.analysis 全部模块，验证：
  1. 不得 import agent.task_runner / gate / checkpoint / budget / limiter /
     clock / evidence_store
  2. 不得 import codeark
  3. 不得 import 模型/网络 SDK（openai / strands / httpx / requests 等）
  4. agent.analysis/** 内不得有文件读写 / 网络 / 子进程调用
"""
from __future__ import annotations

import ast
import pathlib
import unittest

_ROOT = pathlib.Path(__file__).resolve().parents[1] / "agent" / "analysis"

# R3 §2.2 禁止 import 的顶层模块
_BANNED_TOP_LEVEL = {
    "agent.task_runner", "agent.gates", "agent.checkpoint",
    "agent.budget", "agent.limiter", "agent.clock", "agent.evidence_store",
    "codeark",
    "openai", "strands", "httpx", "requests", "aiohttp",
    "socket", "_socket", "urllib", "http",
    "subprocess", "ctypes",
}

# 也禁止 from X import Y 的 X 顶层
_BANNED_FROM_TOP = {
    "task_runner", "gates", "checkpoint", "budget", "limiter",
    "clock", "evidence_store", "codeark",
    "openai", "strands", "httpx", "requests", "aiohttp",
    "socket", "_socket", "urllib", "http",
    "subprocess", "ctypes",
}

_BANNED_CALLS = {"open", "walk", "listdir", "scandir", "glob", "rglob",
                 "system", "popen", "read_text", "read_bytes",
                 "write_text", "write_bytes"}
_BANNED_ATTRS = {"system", "popen", "walk", "listdir", "scandir", "rglob",
                 "open", "read_text", "read_bytes", "write_text", "write_bytes"}


def _iter_py_files() -> list[pathlib.Path]:
    return sorted(_ROOT.rglob("*.py"))


def _check_imports(tree: ast.AST, filename: str) -> list[str]:
    problems = []
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            for alias in node.names:
                top = alias.name.split(".")[0]
                full = alias.name
                if full in _BANNED_TOP_LEVEL or top in _BANNED_FROM_TOP:
                    problems.append(f"{filename}: import {alias.name}")
        elif isinstance(node, ast.ImportFrom):
            mod = node.module or ""
            top = mod.split(".")[0]
            if mod in _BANNED_TOP_LEVEL or top in _BANNED_FROM_TOP:
                problems.append(f"{filename}: from {mod}")
    return problems


def _check_calls(tree: ast.AST, filename: str) -> list[str]:
    problems = []
    for node in ast.walk(tree):
        if isinstance(node, ast.Call):
            fn = node.func
            name = fn.id if isinstance(fn, ast.Name) else (
                fn.attr if isinstance(fn, ast.Attribute) else "")
            if name in _BANNED_CALLS:
                problems.append(f"{filename}: call {name} L{node.lineno}")
        elif isinstance(node, ast.Attribute):
            if node.attr in _BANNED_ATTRS:
                problems.append(f"{filename}: attr .{node.attr} L{node.lineno}")
    return problems


class TestImportDirection(unittest.TestCase):
    """R3 §2.2：整包遍历 agent.analysis 全部模块。"""

    def test_no_banned_imports(self):
        problems = []
        for f in _iter_py_files():
            src = f.read_text(encoding="utf-8")
            tree = ast.parse(src)
            problems.extend(_check_imports(tree, f.name))
        self.assertEqual(problems, [], problems)

    def test_no_file_io_network_subprocess(self):
        problems = []
        for f in _iter_py_files():
            src = f.read_text(encoding="utf-8")
            tree = ast.parse(src)
            problems.extend(_check_calls(tree, f.name))
        self.assertEqual(problems, [], problems)

    def test_no_scan_directory_text(self):
        problems = []
        for f in _iter_py_files():
            src = f.read_text(encoding="utf-8")
            if "scan_directory" in src:
                problems.append(f.name)
        self.assertEqual(problems, [], problems)

    def test_package_has_expected_modules(self):
        """验证包内确实存在预期模块（防止空壳）。"""
        names = {f.stem for f in _iter_py_files()}
        for expected in ("contracts", "ports", "quarantine", "manifest"):
            self.assertIn(expected, names, f"missing module: {expected}")

    def test_blacklist_modules_exist(self):
        """自检：黑名单里的 agent.* 必须对应真实模块（防止拼写错导致漏拦）。"""
        agent_dir = pathlib.Path(__file__).resolve().parents[1] / "agent"
        for mod in _BANNED_TOP_LEVEL:
            if not mod.startswith("agent."):
                continue
            short = mod.split(".", 1)[1]  # e.g. gates, task_runner
            self.assertTrue(
                (agent_dir / f"{short}.py").exists()
                or (agent_dir / short / "__init__.py").exists(),
                f"blacklist entry {mod} does not match real module {short}",
            )

    def test_violating_import_is_detected(self):
        """自检：喂一条违规 import 必须报。"""
        tree = ast.parse("from agent.gates import SubmitGate")
        problems = _check_imports(tree, "fake.py")
        self.assertTrue(len(problems) > 0, "violating import not detected")


if __name__ == "__main__":
    unittest.main()
