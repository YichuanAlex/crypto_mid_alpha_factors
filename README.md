# Cryptocurrency Mid-Alpha Factor Research | 加密货币中频因子研究

<div align="center">

**Quantitative Finance | Crypto | 量化金融 | 加密货币**

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Python](https://img.shields.io/badge/Python-3.12+-blue.svg)](https://www.python.org/)
[![Polars](https://img.shields.io/badge/Polars-1.16+-green.svg)](https://pola.rs/)
[![Research](https://img.shields.io/badge/Research-Quantitative%20Finance-green.svg)]()

**Author | 作者**: YichuanAlex (Zixi Jiang)  
**Email | 邮箱**: jiangzixi1527435659@gmail.com  
**Last Updated | 最后更新**: 2026-03-24

</div>

---

## Overview | 项目概述

**English:**  
This quantitative finance project focuses on developing and evaluating mid-alpha factors for cryptocurrency markets. Using high-frequency trading data from Binance, we construct, evaluate, and analyze factor performance for predicting short-term price movements in crypto assets.

**中文:**  
本量化金融项目专注于开发和评估加密货币市场的中频 Alpha 因子。使用来自 Binance 的高频交易数据，我们构建、评估和分析因子表现，以预测加密资产的短期价格变动。

---

## Research Objectives | 研究目标

**English:**
1. Construct mid-alpha factors from high-frequency trading data
2. Evaluate factor performance using IC (Information Coefficient) and other metrics
3. Analyze factor correlation and redundancy
4. Develop robust factor evaluation framework for crypto markets
5. Generate tradable signals based on factor combinations

**中文:**
1. 从高频交易数据构建中频 Alpha 因子
2. 使用 IC（信息系数）等指标评估因子表现
3. 分析因子相关性和冗余度
4. 为加密货币市场开发稳健的因子评估框架
5. 基于因子组合生成可交易信号

---

## Methodology | 研究方法

**English:**
- **Data Source**: Binance trade data (1-minute frequency)
- **Time Period**: November 2023
- **Data Processing**: Polars for high-performance data manipulation
- **Factor Construction**: 
  - Turnover-based factors
  - Order flow imbalance
  - Volume-weighted metrics
  - Quantile-based signals
- **Evaluation Metrics**:
  - IC (Information Coefficient)
  - ICIR (Information Coefficient Information Ratio)
  - Turnover analysis
  - Correlation checks

**中文:**
- **数据来源**: Binance 交易数据（1 分钟频率）
- **时间**: 2023 年 11 月
- **数据处理**: Polars 高性能数据处理
- **因子构建**: 
  - 基于换手率的因子
  - 订单流不平衡
  - 成交量加权指标
  - 分位数信号
- **评估指标**:
  - IC（信息系数）
  - ICIR（信息系数信息比率）
  - 换手率分析
  - 相关性检查

---

## Project Structure | 项目结构

```
crypto_factor/
│
├── README.md                              # Project documentation | 项目文档
├── LICENSE                                # MIT License | MIT 许可证
├── pyproject.toml                         # Project dependencies | 项目依赖
├── uv.lock                                # Dependency lock file | 依赖锁定文件
│
├── 0_generate_metadata.ipynb              # Metadata generation | 元数据生成
├── 1_convert_raw_parquet.ipynb            # Data conversion | 数据转换
├── 2_calculate_returns.ipynb              # Return calculation | 收益计算
├── 3_evaluation.ipynb                     # Factor evaluation | 因子评估
├── 4_correlation_check.ipynb              # Correlation analysis | 相关性分析
│
├── util.py                                # Utility functions | 工具函数
├── BTC_1min.feather                       # BTC 1-minute data | BTC 1 分钟数据
│
└── __pycache__/                           # Python cache | Python 缓存
```

---

## Installation and Usage | 安装与使用

### Prerequisites | 前置条件

**English:**
- Python 3.12 or higher
- uv package manager (recommended) or pip
- Jupyter Notebook/Lab

**中文:**
- Python 3.12 或更高版本
- uv 包管理器（推荐）或 pip
- Jupyter Notebook/Lab

### Installation Steps | 安装步骤

**English:**
```bash
# 1. Clone the repository
git clone https://github.com/YichuanAlex/crypto_factor.git

# 2. Navigate to project directory
cd crypto_factor

# 3. Install dependencies using uv (recommended)
uv sync

# Or using pip
pip install polars pandas numpy matplotlib seaborn jupyter pyarrow
```

**中文:**
```bash
# 1. 克隆仓库
git clone https://github.com/YichuanAlex/crypto_factor.git

# 2. 进入项目目录
cd crypto_factor

# 3. 使用 uv 安装依赖（推荐）
uv sync

# 或使用 pip
pip install polars pandas numpy matplotlib seaborn jupyter pyarrow
```

### Running the Analysis | 运行分析

**English:**
```bash
# Open Jupyter Notebook
jupyter notebook

# Run notebooks in order:
# 1. 0_generate_metadata.ipynb
# 2. 1_convert_raw_parquet.ipynb
# 3. 2_calculate_returns.ipynb
# 4. 3_evaluation.ipynb
# 5. 4_correlation_check.ipynb
```

**中文:**
```bash
# 打开 Jupyter Notebook
jupyter notebook

# 按顺序运行 notebooks:
# 1. 0_generate_metadata.ipynb
# 2. 1_convert_raw_parquet.ipynb
# 3. 2_calculate_returns.ipynb
# 4. 3_evaluation.ipynb
# 5. 4_correlation_check.ipynb
```

---

## Key Features | 主要特性

**English:**
1. **High-Performance Data Processing**: Built with Polars for fast data manipulation
2. **Modular Notebook Pipeline**: Clear separation of data processing stages
3. **Comprehensive Factor Evaluation**: Multiple metrics for robust assessment
4. **Correlation Analysis**: Detect and remove redundant factors
5. **Production-Ready Code**: Type hints and clean code structure

**中文:**
1. **高性能数据处理**: 使用 Polars 构建快速数据操作
2. **模块化 Notebook 流程**: 清晰的数据处理阶段分离
3. **全面的因子评估**: 多个指标用于稳健评估
4. **相关性分析**: 检测和移除冗余因子
5. **生产就绪代码**: 类型提示和清晰的代码结构

---

## Dependencies | 依赖项

**English:**
```toml
[project]
name = "crypto-mid-alpha"
version = "0.1.0"
dependencies = [
    "arrow>=1.3.0",
    "black>=24.10.0",
    "jupyter>=1.1.1",
    "matplotlib>=3.9.3",
    "numpy>=2.1.3",
    "pandas>=2.2.3",
    "polars>=1.16.0",
    "pyarrow>=18.1.0",
    "ruff>=0.8.3",
    "seaborn>=0.13.2",
    "tqdm>=4.67.1",
]
```

**中文:**
```toml
[project]
name = "crypto-mid-alpha"
version = "0.1.0"
dependencies = [
    "arrow>=1.3.0",
    "black>=24.10.0",
    "jupyter>=1.1.1",
    "matplotlib>=3.9.3",
    "numpy>=2.1.3",
    "pandas>=2.2.3",
    "polars>=1.16.0",
    "pyarrow>=18.1.0",
    "ruff>=0.8.3",
    "seaborn>=0.13.2",
    "tqdm>=4.67.1",
]
```

---

## License | 许可证

**English:**
This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

**中文:**
本项目采用 MIT 许可证 - 详见 [LICENSE](LICENSE) 文件。

---

## Contact | 联系方式

**English:**
- **Author**: Zixi Jiang (YichuanAlex)
- **Email**: jiangzixi1527435659@gmail.com
- **LinkedIn**: https://www.linkedin.com/in/zixijiang/
- **GitHub**: https://github.com/YichuanAlex

**中文:**
- **作者**: 姜子曦 (YichuanAlex)
- **邮箱**: jiangzixi1527435659@gmail.com
- **领英**: https://www.linkedin.com/in/zixijiang/
- **GitHub**: https://github.com/YichuanAlex

---

## Keywords | 关键词

**English:**  
Cryptocurrency, High-Frequency Trading, Factor Investing, Quantitative Finance, Alpha Factors, Binance, Polars, IC Analysis, Signal Processing

**中文:**  
加密货币、高频交易、因子投资、量化金融、Alpha 因子、Binance、Polars、IC 分析、信号处理

---

<div align="center">

**Thank you for your interest in this research!**  
**感谢您对本研究的关注!**

⭐ **If you find this project helpful, please give it a star!**  
**如果您觉得本项目有帮助，请给个星星!**

</div>
