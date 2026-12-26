# 阿里云 Agent 攻防 · **P2-1 开工单（第一批：端口与 R3 已定义契约）** · 给 WorkBuddy · 2026-12-26

> **状态：正式开工单（可执行）。** 依据：GPT建议19（P2 任务书审核：T1 修改后通过、T2 调查完成前不启动 P2）→ 用户 2026-12-26 拍板「今天要能做题、提速」并授权；**GPT 同日回复：同意调整——P2-1 不依赖剩余调查的部分可立即开工**（限 ports 与 R3 已明确的契约；T1 不变：任务书 B 类增量仍须二审；**不包括** P2-2、P2-3、P2-4）。
> **先读**：`三伙伴-任务书/阿里云Agent攻防-P2-四Agent流水线Mock闭环-给WorkBuddy-20261226.md`（**v2**，sha16 `d0a208dc0cc00c3b`）的 §一、§二、§三 3.1–3.4、§十 A（M1–M20）；以及 R3 §4.1–§4.4、§4.6 与 R3.1 A.1 / A.2 / C。
> **基线**：agent-arena HEAD `ce9e4dd`（未 commit）；全量 498 OK；verify-arena PASS；`arcanum-spark` master `a96626a` 只读；冻结 `docs/架构-v0.2.3e-20261223.md` 不改。

## 一、本批只做这些（严格清单）

**新增文件（只许这 4 个）**

| 文件 | 内容 |
|---|---|
| `agent/analysis/ports.py` | 五个 Protocol：`AnalysisEngine`、`ModelGatewayPort`、`ToolPort`、`RunContextPort`、`RunJournalPort`；端口相关异常与类型（如 `ModelCallUnknownError`、`BudgetSnapshot`）按 R3 §4.3–§4.7 原文。只放定义，不放实现。 |
| `agent/analysis/contracts.py` | **只放 R3 已定义的契约**：`AnalysisRequest`、`TaskInput`、`InputManifest`（含 M1 各项：路径、字节数、按原始字节的 sha256、是否跳过及原因）、`ConfigSnapshot`（含 `max_rendered_prompt_bytes` 字段，M4）、`AnalysisResult`、`StageDetail`、`AnalysisError`（kind 四值唯一枚举，R3.1 A.1）、`ModelCallRequest`、`ModelResponse`、`SubmissionPayload`（信封 only）。 |
| `tests/test_architecture_imports.py` | 整包 import 方向（R3 §2.2）：遍历 `agent.analysis` 全部模块，不得 import `agent.task_runner`/`gate`/`checkpoint`/`budget`/`limiter`/`clock`/`evidence_store`/`codeark`/模型或网络 SDK（`openai`/`strands`/`httpx`/`requests` 等）；`agent/analysis/**` 不得有文件读写/网络/子进程。 |
| `tests/test_analysis_contracts.py` | **只放不涉及主项目 schemas 的部分**：INV-1～INV-8 每条 1 正例 + ≥1 反例、枚举约束（INV-8）、`stages_*` 严格派生（INV-7）、`stage_details` 恰 7 阶段各一次、字段存在性与必填、`AnalysisResult.stop_reason` 与 `task.stop_reason` 不混用（字段归属，R3.1 B 的硬规则）。 |

**交付物（回执）**：`reports/p2-1-实施回执-20261226.md`、`reports/p2-1-测试输出-20261226.txt`（全量带 `-v` 的原始输出 + `verify-arena.sh` 原始输出）。

## 二、不许做的（红线）

- **不改**任何既有文件（`agent/task_runner.py`、`agent/evidence_store.py`、`agent/analysis/quarantine.py`、P1 的 tools/** 等一律不动；这两处的改动属 P2-4 / P2-2）。
- **不提前搬运**四个 Agent 的业务逻辑、主项目 `models/schemas.py` 的模型（那属 P2-3 / 依赖调查 06 的等价验证）、`graph/pipeline.py`、`engine.py`、`evidence_bridge.py`、`redact.py`、`adapters/*`、任何 journal/账本实现。
- **不擅自补写调查尚未确认的接口**；遇到依赖调查才能决定的事 → 在回执里单列 **BLOCKED**（哪一条、为什么需要调查、你建议的选项），**不猜、不写**。
- 不扩大修改范围；不触碰 `arcanum-spark`、不改冻结 `v0.2.3e`；不引入第三方依赖（零第三方：stdlib 实现，dataclass 而非 pydantic）；不 commit / push。
- 不使用 `dry=True` 那一套当 Mock；本批不涉及模型调用。

## 三、实现要求（对齐任务书 v2）

- 一切以 R3 / R3.1 原文的字段名与语义为准；不要自创字段名或自改枚举；R3.1 已经替换 R3 的三处（错误枚举、停止原因映射、不变量）以 R3.1 为准。
- `AnalysisError.kind` 只有 `input_limit | contract | internal | port_unavailable`；`stage` 取值照 R3 §4.3。
- `ModelCallRequest` / `ModelResponse` 的三身份（`request_id` / `attempt` / `operation_id`）与字段照 R3 §4.4 表；`ModelResponse.usage` 分 `model_reported` / `gateway_measured`。
- `ConfigSnapshot` 要能承载 `max_rendered_prompt_bytes`（M4）与输入上限类配置（字段名按任务书 v2 与调查/设计原文，不得自名）。
- 所有契约对象必须有明确的序列化辅助（`to_dict` 之类的最少集合）以便测试断言；**不要**为对齐 pydantic 的 `model_dump` 语义下结论（等价验证在 P2-3 前由调查 06 的黄金样例来做）。
- 测试只依赖 stdlib；跑全量时照例检查哨兵 `reports/.qa_verify_running`（跑前后各查一次）。

## 四、验收（ZCode 独立复核 → GPT 二审 B 类增量）

- ZCode：读码 + 全量 498 仍过 + `verify-arena.sh` PASS + 既有 498 项一个没改 + 自写探针（整包 import 方向、INV 正反例）+ 负控（例如放开 kind 枚举 → 对应测试必须失败）。
- 通过后交 GPT 针对 **B 类增量** 二审（T1 不变：任务书 B 类条目仍待调查后补），再决定是否进下一批（P2-2）。

## 五、交付格式

回一盘：① 文件清单 + sha16；② 全量与 verify 的原始输出（带 `-v`）；③ 「验收项 → 测试名」对照表（INV-1～INV-8、枚举、派生、字段归属）；④ **BLOCKED 清单**；⑤ 偏差 / NOT TESTED；⑥ 声明（未改既有文件、未动主项目/冻结、未 commit/push）。

---
*ZCode 主会话，2026-12-26；P2-1 第一批开工单（用户授权 + GPT 同意并行；不含 P2-2/3/4）。*
