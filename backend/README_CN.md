# MarketPilot 后端服务

MarketPilot 的后端服务，基于 **FastAPI** 构建。提供数据聚合、策略执行和 AI 分析能力。

## 功能特性

- **FastAPI**: 高性能、易于学习、快速编码、生产就绪的 Web 框架。
- **AI 集成**: 集成 LLM 进行市场分析 (兼容 OpenAI/Gemini)。
- **数据源**: 支持 Alpha Vantage, AkShare, Yahoo Finance 等数据连接器。
- **策略引擎**: 回测和信号生成逻辑。

## 环境要求

- Python 3.8 或更高版本
- pip (Python 包管理工具)

## 安装步骤

1.  **进入后端目录:**

    ```bash
    cd backend
    ```

2.  **创建虚拟环境 (可选但推荐):**

    ```bash
    python -m venv venv
    # Windows 激活
    .\venv\Scripts\activate
    # macOS/Linux 激活
    source venv/bin/activate
    ```

3.  **安装依赖:**

    ```bash
    pip install -r requirements.txt
    ```

## 配置

1.  确保 `backend` 目录下存在 `.env` 文件。
2.  在 `.env` 中配置 API 密钥和设置:

    ```env
    PROJECT_NAME="MarketPilot"
    API_V1_STR="/api/v1"
    BACKEND_CORS_ORIGINS=["http://localhost:3000"]
    
    # AI 提供商 (openai / gemini / custom)
    AI_PROVIDER="openai"
    AI_API_KEY="your_api_key_here"
    AI_MODEL="gpt-4"
    ```

## 运行应用

使用热重载模式启动开发服务器:

```bash
uvicorn main:app --reload
```

API 服务将在 `http://localhost:8000` 启动。

## API 文档

服务启动后，您可以访问交互式 API 文档:

- **Swagger UI**: [http://localhost:8000/docs](http://localhost:8000/docs)
- **ReDoc**: [http://localhost:8000/redoc](http://localhost:8000/redoc)
