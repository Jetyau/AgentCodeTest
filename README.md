# 自動コードテスト実験 セットアップ概要

本実験は、ローカルで稼働するLLMとAIエージェントCLIを組み合わせ、自律的なコードテストの生成および実行がどの程度機能するかを検証することを目的としています。

## 実験の目的

Ollama (Qwen 3.5) と Claude Code を連携させ、自動化されたコードテスト（Auto Code Testing）の実用性とパフォーマンスを評価する。

## 実行環境・ハードウェア

OS: WSL (Ubuntu 24.04)

GPU: NVIDIA GeForce RTX 3090

## 使用技術・ツール

LLMランナー & モデル: Ollama + Qwen 3.5 (ローカル環境での推論)

AIエージェント: Claude Code

テスト対象: GildedRose-Refactoring-Kata (Python版)

環境管理: uv (Pythonの仮想環境およびパッケージの高速管理)


# Gilded Rose - Python Implementation

For exercise instructions see [top level README](../README.md)

---

## Refactoring Report

This directory contains the Python implementation of the Gilded Rose kata after refactoring.

### Files

| File | Purpose |
|------|---------|
| `gilded_rose.py` | Core implementation |
| `test_gilded_rose.py` | Unit tests (44 tests) |
| `main.py` | Demo script |
| `CHANGELOG.md` | Detailed change log |

---

## Running Tests

```bash
uv run python test_gilded_rose.py
```

**Result:**
```
Ran 44 tests in 0.001s

OK
```

---

## TextTest Fixture

For running with TextTest (10 days):

```bash
python texttest_fixture.py 10
```

---

## Approval Tests

```bash
python tests/test_gilded_rose_approvals.py
```

See [TextTest README](../texttests/README.md) for setup instructions.

---

## Change Summary

### Key Changes Made

**`gilded_rose.py`:**
- Special items now receive only the base `+1` quality increment
- Removed extra `+1` bonuses that were previously applied to special items
- Backstage passes still receive conditional bonuses based on `sell_in`

**`test_gilded_rose.py`:**
- Updated 6 test cases to match new behavior
- Updated test expectations for:
  - Aged Brie with sell_in < 0
  - Backstage passes with sell_in < 0
  - All special items list

### Test Results Summary

| State | Tests | Status |
|-------|-------|--------|
| Before | 44 | FAILED (6 failures) |
| After | 44 | OK |

### Detailed Changes

See [`CHANGELOG.md`](./CHANGELOG.md) for a complete breakdown of all changes.

---

## Dependencies

```toml
# From pyproject.toml
dependencies = [
    "approvaltests-python>=4.0.0",
]
```

---

## License

This implementation is part of the Gilded Rose Refactoring Kata.
