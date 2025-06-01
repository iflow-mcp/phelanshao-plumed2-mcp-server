# PLUMED2 MCP 服务器开发计划

## 1. 项目目标

创建一个智能的 PLUMED 输入文件生成和优化 MCP 服务器，能够根据用户需求生成优化的 PLUMED 输入文件，提供性能优化建议和错误诊断，并支持多种分子动力学模拟场景。

## 2. 核心功能

参考用户提供的详细需求文档，主要包括：

*   **工具 (Tools)**:
    *   `generate_plumed_input`: 生成 PLUMED 输入文件。
    *   `validate_plumed_syntax`: 验证 PLUMED 语法。
    *   `optimize_plumed_performance`: 优化 PLUMED 性能。
    *   `get_plumed_templates`: 获取 PLUMED 模板。
*   **资源 (Resources)**:
    *   `plumed_documentation`: 查询 PLUMED 文档 (通过 context7)。
    *   `best_practices`: 获取最佳实践 (通过 context7，如果可用)。
*   **核心逻辑**:
    *   输入文件生成策略
    *   语法验证引擎
    *   性能优化器
    *   模板系统

## 3. 开发阶段和进度 (预计总时长：10 周)

### 阶段一：基础框架和核心工具搭建 (预计 2 周)

*   **任务 1.1: 项目初始化和环境配置 (第 1 天)**
    *   在 `F:/develop/plumed2-mcp-server/11/` 下创建项目目录 `plumed_mcp_server`。
    *   设置 Python 虚拟环境，安装 `fastmcp` 等。
    *   初始化 Git。
*   **任务 1.2: MCP 服务器基本骨架 (第 1-2 天)**
    *   使用 `fastmcp` 在 `plumed_mcp_server` 内创建基础服务器。
*   **任务 1.3: 工具 `get_plumed_templates` 实现 (第 2-4 天)**
    *   在 `plumed_mcp_server/logic/templates.py` 中实现 `TEMPLATES` 字典。
    *   在 `plumed_mcp_server/tools/get_templates.py` 中实现工具逻辑。
    *   编写单元测试。
*   **任务 1.4: 工具 `validate_plumed_syntax` 初步实现 (第 4-7 天)**
    *   在 `plumed_mcp_server/logic/syntax_parser.py` 中实现初步语法解析和关键词检查。
    *   在 `plumed_mcp_server/tools/validate_syntax.py` 中实现工具接口。
    *   编写单元测试。
*   **任务 1.5: 资源占位符 (第 7 天)**
    *   在 `plumed_mcp_server/resources/plumed_resources.py` 中定义 `plumed_documentation` 和 `best_practices` 资源 URI 结构。

### 阶段二：核心生成逻辑和语法验证增强 (预计 3 周)

*   **任务 2.1: `generate_plumed_input` 工具 - 核心逻辑 (第 8-12 天)**
    *   在 `plumed_mcp_server/logic/` 下创建 `cv_generator.py`, `bias_generator.py`, `output_generator.py` 实现CV、偏置、输出生成的基础逻辑。
    *   在 `plumed_mcp_server/tools/generate_input.py` 中整合逻辑。
    *   单元测试。
*   **任务 2.2: `validate_plumed_syntax` 增强 (第 12-15 天)**
    *   增强 `plumed_mcp_server/logic/syntax_parser.py` 中的语法解析，参数和引用检查。
    *   单元测试。
*   **任务 2.3: `MOLINFO` 和 `GROUP` 支持 (第 15-18 天)**
    *   在生成和验证逻辑中添加支持。
*   **任务 2.4: `context7` 集成初步调研 (第 18-21 天)**
    *   学习 `context7` 使用，调研文档查询方法。考虑在 `plumed_mcp_server/utils/context7_client.py` 中封装交互。

### 阶段三：性能优化、高级功能和 `context7` 集成 (预计 3 周)

*   **任务 3.1: 工具 `optimize_plumed_performance` 实现 (第 22-25 天)**
    *   在 `plumed_mcp_server/logic/performance_optimizer.py` 中实现性能优化逻辑和建议。
    *   在 `plumed_mcp_server/tools/optimize_performance.py` 中实现工具接口。
    *   单元测试。
*   **任务 3.2: `generate_plumed_input` 高级功能 (第 25-28 天)**
    *   支持更多 CV 类型、偏置方法、副本交换。
*   **任务 3.3: `context7` 集成实现 (第 28-31 天)**
    *   实现通过 `context7` 查询 PLUMED 文档，更新 `plumed_mcp_server/resources/plumed_resources.py`。
*   **任务 3.4: 分析工具支持 (初步) (第 31-33 天)**
    *   在生成和验证中初步支持分析工具 (`HISTOGRAM/FES`, `REWEIGHT`)。

### 阶段四：测试、文档和完善 (预计 2 周)

*   **任务 4.1: 端到端测试 (第 34-36 天)**
    *   在 `plumed_mcp_server/tests/` 目录下创建全面的测试用例。
*   **任务 4.2: 错误处理和响应格式完善 (第 36-38 天)**
*   **任务 4.3: 代码审查和重构 (第 38-39 天)**
*   **任务 4.4: 编写项目文档 (README 等) (第 39-40 天)**
    *   创建 `F:/develop/plumed2-mcp-server/11/plumed_mcp_server/README.md`。
*   **任务 4.5: 最终测试和发布准备 (第 40-42 天)**

## 4. 项目目录结构 (在 `F:/develop/plumed2-mcp-server/11/` 下)

```
plumed_mcp_server/
├── main.py                     # MCP 服务器入口点
├── server_info.json            # 服务器元数据 (由 fastmcp 生成或手动创建)
├── tools/
│   ├── __init__.py
│   ├── generate_input.py
│   ├── validate_syntax.py
│   ├── optimize_performance.py
│   └── get_templates.py
├── resources/
│   ├── __init__.py
│   └── plumed_resources.py
├── logic/
│   ├── __init__.py
│   ├── cv_generator.py
│   ├── bias_generator.py
│   ├── output_generator.py
│   ├── syntax_parser.py
│   ├── performance_optimizer.py
│   └── templates.py
├── utils/                      # 可选，用于辅助功能如 context7 客户端
│   ├── __init__.py
│   └── context7_client.py
├── tests/
│   ├── __init__.py
│   ├── test_generate_input.py
│   # ... 其他测试文件
└── README.md                   # 项目说明
DEVELOPMENT_PLAN.md             # 本文件
```

## 5. 技术栈

*   Python 3.x
*   `fastmcp` (MCP 服务器框架)
*   `mcp_python_sdk` (用于客户端测试或交互)
*   `context7` MCP Server (用于文档查询等)
*   Standard Python testing libraries (e.g., `unittest` or `pytest`)

## 6. 注意事项

*   代码中不使用中文，注释可以使用中文。
*   所有与 PLUMED2 文档、`mcp_python_sdk`、`fastmcp` 开发相关的查询将通过 `context7` MCP 服务器进行。
*   严格遵循用户提供的 PLUMED2 MCP 服务器开发指南中的各项要求。
*   所有文件路径在工具使用时需相对于工作空间 `f:/develop/plumed2-mcp-server`。例如，此计划文件路径为 `11/DEVELOPMENT_PLAN.md`。