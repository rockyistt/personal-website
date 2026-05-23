"""
Luqi Dong - Professional Portfolio Website
Modern, Enterprise-Grade Design with Bilingual Support
Deployed on Vercel Serverless
"""

from flask import Flask, render_template_string, request

app = Flask(__name__)
app.config["SECRET_KEY"] = "prod-secret-key-vercel"

# Enhanced Bilingual Content Data Structure
PROFILE = {
    "name_en": "Luqi Dong",
    "name_zh": "董鲁祺",
    "title_en": "PhD Researcher | Data Scientist | GeoAI LLM Specialist",
    "title_zh": "博士研究员 | 数据科学家 | 时空智能大模型研究员",
    "location_en": "Enschede, Netherlands",
    "location_zh": "荷兰恩斯赫德",
    "email": "l.rockydong@outlook.com",
    "linkedin": "https://www.linkedin.com/in/luqi-dong-3a55bb23b/",
    "github": "https://github.com/rockyistt",
}

PROFILE_BIO = {
    "en": """LLM Engineering Consultant and AI Solutions Engineer with a PhD background, specialized in large language models, spatial intelligence, and scalable AI systems. Experienced in end-to-end LLM pipelines, including instruction data generation, LoRA/PEFT optimization, and Retrieval-Augmented Generation (RAG). Currently delivering production-grade AI solutions at Accenture while pursuing doctoral research on mobility behavior modeling and urban accessibility.""",
    "zh": """拥有PhD背景的大模型工程咨询师和AI解决方案工程师，专注于生成式AI、大语言模型和可扩展AI系统的设计与落地。具有端到端LLM应用管道开发经验，涵盖指令微调、LoRA/PEFT优化和检索增强生成(RAG)等关键技术。目前在埃森哲担任实习生同时从事博士研究，专注于共享出行用户行为建模与城市可达性研究。"""
}

EXPERTISE = {
    "en": [
        {"category": "LLM & AI Engineering", "skills": ["Fine-tuning (LoRA, PEFT)", "RAG Systems", "Instruction Data Engineering", "Hugging Face", "PyTorch", "CodeLlama-7B"]},
        {"category": "Data Science & ML", "skills": ["Latent Class Models", "Discrete Choice Modeling", "Causal Inference", "A/B Testing", "Statistical Analysis", "Neural Networks"]},
        {"category": "Spatial Intelligence & GIS", "skills": ["GPS Trajectory Analysis", "POI Modeling", "Urban Accessibility", "GeoPandas", "Spatial Indexing", "ArcGIS"]},
        {"category": "Data Engineering", "skills": ["Big Data Processing (136GB+)", "ETL Pipelines", "Data Quality Framework", "Python", "SQL", "Git"]},
        {"category": "Analytics & Visualization", "skills": ["Power BI (Interactive Dashboards)", "Data Storytelling", "Statistical Inference", "API Integration"]},
        {"category": "Soft Skills", "skills": ["Cross-functional Leadership", "Research Design", "Technical Writing", "Mentoring", "Problem Solving"]}
    ],
    "zh": [
        {"category": "大语言模型与AI工程", "skills": ["微调 (LoRA/PEFT)", "RAG系统", "指令数据工程", "Hugging Face", "PyTorch", "CodeLlama-7B"]},
        {"category": "数据科学与机器学习", "skills": ["潜类模型", "离散选择模型", "因果推断", "A/B测试", "统计分析", "神经网络"]},
        {"category": "空间智能与GIS", "skills": ["GPS轨迹分析", "POI建模", "城市可达性", "GeoPandas", "空间索引", "ArcGIS"]},
        {"category": "数据工程", "skills": ["大数据处理 (136GB+)", "ETL管道", "数据质量框架", "Python", "SQL", "Git"]},
        {"category": "分析与可视化", "skills": ["Power BI 仪表板", "数据叙事", "统计推断", "API集成"]},
        {"category": "软技能", "skills": ["跨职能领导", "研究设计", "技术写作", "导师指导", "问题求解"]}
    ]
}

EXPERIENCES = {
    "en": [
        {
            "title": "AI/LLM Test Automation & Insight Extraction",
            "company": "Accenture NL | Industry X Division",
            "period": "Nov 2025 - Present",
            "location": "Netherlands",
            "highlights": [
                "Designed and delivered end-to-end LLM-driven automation solution replacing manual GIS test authoring",
                "Built two-stage fine-tuned CodeLlama-7B framework with LoRA/PEFT achieving 35%+ efficiency gains",
                "Engineered JSON-to-instruction pipeline converting 44,000+ raw GIS records into 863 high-quality training data",
                "Designed hybrid RAG system (dense cosine + weighted keyword) with OOD calibration for robustness",
                "Delivered production-ready solution targeting 30% reduction in validation effort for Energy & Utility clients"
            ]
        },
        {
            "title": "Shared Mobility User Behavior Modeling & Spatial Intelligence",
            "company": "University of Twente | PhD Research",
            "period": "Oct 2021 - Present",
            "location": "Netherlands",
            "highlights": [
                "Architected high-frequency web scraper harvesting 4-city geolocation data for behavioral analysis",
                "Developed Latent Class Models and Binary Logit models identifying user segments and behavioral drivers",
                "Implemented data quality framework ensuring high-fidelity inputs for advanced statistical modeling",
                "Created interactive Power BI dashboards identifying user growth opportunities through behavioral classification",
                "Analyzed socio-economic and behavioral variables forecasting usage barriers for mobility providers"
            ]
        },
        {
            "title": "Spatiotemporal Modeling of Urban Accessibility (GPS Trajectories)",
            "company": "Beijing Jiaotong University | Master Thesis",
            "period": "Sep 2018 - June 2021",
            "location": "China",
            "highlights": [
                "Engineered end-to-end data pipeline processing 136GB of Floating Car Data (GPS trajectories)",
                "Integrated trajectory datasets with POI data for spatial context enrichment",
                "Applied K-means and DBSCAN clustering discovering distinct urban accessibility zones",
                "Developed spatial accessibility models incorporating POI entropy and reliability constraints",
                "Published research in Journal of Advanced Transportation (2021)"
            ]
        }
    ],
    "zh": [
        {
            "title": "AI/LLM测试自动化与信息抽取系统",
            "company": "埃森哲 (Accenture NL) | Industry X部门",
            "period": "2025年11月 - 至今",
            "location": "荷兰",
            "highlights": [
                "主导设计并交付端到端LLM驱动的GIS自动化测试方案，取代传统人工编写流程",
                "构建基于CodeLlama-7B的两阶段微调框架，使用LoRA/PEFT技术，实现35%+效率提升",
                "开发JSON-to-instruction管道，将44000+原始GIS记录精炼为863条高质量训练数据",
                "设计混合RAG系统（密集余弦相似度+加权关键词），通过OOD校准增强鲁棒性",
                "交付产业级AI解决方案，为能源与公用事业客户减少30%验证工作量"
            ]
        },
        {
            "title": "共享微出行用户行为建模与空间智能系统",
            "company": "荷兰特温特大学 | 博士研究项目",
            "period": "2021年10月 - 至今",
            "location": "荷兰",
            "highlights": [
                "架构高频网页爬虫系统，监测4个城市共享出行地理位置数据",
                "开发潜类选择模型和二项Logit模型识别用户分群和行为驱动因素",
                "实现数据质量框架确保高保真输入用于高级统计建模",
                "创建交互式Power BI仪表板，通过行为分类识别用户增长机会",
                "分析社经学和行为学变量预测影响出行工具使用的障碍"
            ]
        },
        {
            "title": "基于GPS轨迹的城市可达性时空建模",
            "company": "北京交通大学 | 硕士论文项目",
            "period": "2018年9月 - 2021年6月",
            "location": "中国",
            "highlights": [
                "工程化设计端到端数据处理管道，高效处理136GB浮动车GPS轨迹数据",
                "集成轨迹数据与POI数据进行空间语境丰富化",
                "应用K-means和DBSCAN聚类发现不同城市可达性特征分区",
                "开发融合POI熵度与可靠性约束的空间可达性模型",
                "在《Advanced Transportation》期刊发表研究成果 (2021)"
            ]
        }
    ]
}

EDUCATION = {
    "en": [
        {"school": "University of Twente",          "degree": "Ph.D.",    "field": "Transport Engineering & Management", "year": "2021 - 2027", "location": "Enschede, NL"},
        {"school": "Beijing Jiaotong University",   "degree": "Master",   "field": "Transport Planning & Management",    "year": "2018 - 2021", "location": "Beijing, CN"},
        {"school": "Chongqing Jiaotong University", "degree": "Bachelor", "field": "Transportation",                     "year": "2014 - 2018", "location": "Chongqing, CN"},
    ],
    "zh": [
        {"school": "荷兰特温特大学", "degree": "博士", "field": "交通工程与管理", "year": "2021 - 2027", "location": "恩斯赫德，荷兰"},
        {"school": "北京交通大学", "degree": "硕士", "field": "交通规划与管理", "year": "2018 - 2021", "location": "北京，中国"},
        {"school": "重庆交通大学", "degree": "学士", "field": "交通运输", "year": "2014 - 2018", "location": "重庆，中国"},
    ]
}

AWARDS = {
    "en": [
        "2nd Prize, 16th China Post-Graduate Mathematical Contest in Modeling(Top 14.5%)",
        "Merit Student Award of Chongqing(2/800)",
        "National Scholarship",
    ],
    "zh": [
        "第16届全国研究生数学建模竞赛二等奖(前14.5%)",
        "重庆市三好学生(2/800)",
        "国家奖学金",
    ]
}

PUBLICATIONS = {
    "en": [
        {"title": "Factors affecting the use and option use of shared mopeds and bicycles: Evidence from Dutch metropolitan cities",
         "journal": "Travel Behaviour and Society", 
         "year": 2026, 
         "doi": "https://doi.org/10.1016/J.TBS.2025.101204"},
        {"title": "GPS Trajectory Trajectory-Based Spatio Spatio-Temporal Variations of Traffic Accessibility under Public Health Emergency Consideration",
         "journal": "Journal of Advanced Transportation", 
         "year": 2021, 
         "doi": "https://doi.org/10.1155/2021/8854451"},
        {"title": "Analysis of Spatio-Temporal Characteristics of Healthcare Accessibility Considering Travel Time Reliability",
         "conference": "the 5th International Conference on Information Science, Computer Technology and Transportation", 
         "year": 2020, 
         "location": "Shenyang, China"},
        {"title": "The role of transport mode preferences in shaping job accessibility and inequalities among public transport users",
         "journal": "Journal of Transport Geography", 
         "year": 2026, 
         "status": "Under review"},
    ],
    "zh": [
{"title": "Factors affecting the use and option use of shared mopeds and bicycles: Evidence from Dutch metropolitan cities",
         "journal": "Travel Behaviour and Society", 
         "year": 2026, 
         "doi": "https://doi.org/10.1016/J.TBS.2025.101204"},
        {"title": "GPS Trajectory Trajectory-Based Spatio Spatio-Temporal Variations of Traffic Accessibility under Public Health Emergency Consideration",
         "journal": "Journal of Advanced Transportation", 
         "year": 2021, 
         "doi": "https://doi.org/10.1155/2021/8854451"},
        {"title": "Analysis of Spatio-Temporal Characteristics of Healthcare Accessibility Considering Travel Time Reliability",
         "conference": "the 5th International Conference on Information Science, Computer Technology and Transportation", 
         "year": 2020, 
         "location": "Shenyang, China"},
        {"title": "The role of transport mode preferences in shaping job accessibility and inequalities among public transport users",
         "journal": "Journal of Transport Geography", 
         "year": 2026, 
         "status": "Under review"},
    ]
}

PATENTS = {
    "en": [
        {"title": "A trajectory-data based method to compute healthcare accessibility with uncertainty", "number": "CN112487309A", "date": "Jun 21, 2024"},
        {"title": "A forecasting method for the demand of shared bike around metro station", "number": "CN112258029B", "date": "Apr 9, 2024"},
    ],
    "zh": [
        {"title": "一种基于GPS轨迹数据的不确定性医疗可达性计算方法", "number": "CN112487309A", "date": "2024年6月21日"},
        {"title": "一种地铁站周边共享单车需求预测方法", "number": "CN112258029B", "date": "2024年4月9日"},
    ]
}

PROJECTS = {
    "en": [
        {
            "id": "llm_automation",
            "title": "LLM-Driven GIS Test Automation Framework",
            "category": "AI/LLM Engineering",
            "year": "2025",
            "tags": ["CodeLlama-7B", "LoRA/PEFT", "RAG", "GIS Testing"],
            "summary": "End-to-end automation solution for GIS test authoring using fine-tuned large language models",
            "description": """
This project involved designing and implementing a sophisticated AI-driven automation framework that revolutionizes GIS test authoring processes. The solution utilizes a fine-tuned CodeLlama-7B model with LoRA/PEFT optimization to achieve a 35%+ efficiency improvement.

**Key Achievements:**
- Designed two-stage fine-tuned CodeLlama-7B framework achieving state-of-the-art performance
- Built hybrid RAG system combining dense cosine similarity with weighted keyword search and OOD calibration
- Engineered JSON-to-instruction pipeline converting 44,000+ GIS records into 863 high-quality training examples
- Delivered production-ready solution targeting 30% reduction in validation effort
- Applied to energy and utility industry clients with measurable ROI

**Technical Stack:**
- PyTorch, Hugging Face Transformers, LoRA/PEFT
- FAISS for RAG indexing, JSON data processing
- Production deployment on Azure cloud infrastructure

**Impact:**
This automation solution dramatically reduced manual effort in GIS test specification, enabling faster time-to-market for geospatial applications while maintaining high quality standards.
            """
        },
        {
            "id": "mobility_modeling",
            "title": "Shared Mobility User Behavior Modeling System",
            "category": "Data Science & Spatial Intelligence",
            "year": "2021-Present",
            "tags": ["Latent Class Models", "Behavior Segmentation", "Power BI", "Web Scraping"],
            "summary": "Multi-city behavioral analysis system for shared mobility platforms using advanced statistical modeling",
            "description": """
An ongoing doctoral research project developing a comprehensive understanding of shared mobility user behavior across multiple cities. This system employs advanced statistical models to identify user segments and behavioral patterns.

**Research Components:**
- Architected high-frequency web scraper harvesting real-time geolocation data from 4 metropolitan cities
- Developed Latent Class Models and Binary Logit models for user segmentation and behavior prediction
- Implemented comprehensive data quality framework ensuring high-fidelity inputs for statistical analysis
- Created interactive Power BI dashboards for stakeholder communication and insight discovery
- Analyzed socio-economic and behavioral variables to predict adoption barriers

**Datasets & Scale:**
- 4 major cities with continuous monitoring
- Thousands of daily user records
- Multi-dimensional behavioral features

**Deliverables:**
- Peer-reviewed journal publications in top transportation journals
- Interactive dashboards for mobility operators
- Actionable insights for policy makers and service providers

**Societal Impact:**
Research findings inform urban mobility policy and help service providers optimize their offerings for diverse user segments.
            """
        },
        {
            "id": "accessibility_modeling",
            "title": "Spatiotemporal Urban Accessibility Analysis from GPS Trajectories",
            "category": "Spatial Intelligence & GIS",
            "year": "2018-2021",
            "tags": ["K-means Clustering", "DBSCAN", "Floating Car Data", "Spatial Analysis"],
            "summary": "Master's thesis research on urban accessibility using 136GB of GPS trajectory data from floating car fleets",
            "description": """
Comprehensive research project analyzing urban accessibility patterns through analysis of large-scale GPS trajectory data. This work demonstrates the power of big data techniques in understanding urban mobility and accessibility.

**Research Scope:**
- Engineered end-to-end data processing pipeline handling 136GB of Floating Car Data (FCD)
- Integrated trajectory datasets with Point-of-Interest (POI) data for comprehensive spatial context
- Applied advanced clustering algorithms (K-means and DBSCAN) to identify accessibility zones
- Developed spatial accessibility models incorporating POI entropy and reliability constraints

**Technical Innovation:**
- Novel approach to combining movement data with spatial context
- Robust handling of high-dimensional spatiotemporal data
- Uncertainty quantification in accessibility measurements

**Outcomes:**
- Published in Journal of Advanced Transportation (2021) - a top-tier transportation research journal
- Demonstrated how historical trajectory data reveals urban structure and accessibility patterns
- Methods applicable to traffic planning, emergency response, and location-based services

**Practical Applications:**
- Urban planning and infrastructure development
- Emergency medical services optimization
- Retail location analysis
- Smart city applications
            """
        },
        {
            "id": "data_pipeline",
            "title": "Scalable ETL Data Pipeline for Transportation Big Data",
            "category": "Data Engineering",
            "year": "2020-2025",
            "tags": ["Python", "SQL", "Data Quality", "136GB+ Processing"],
            "summary": "Production-grade data pipeline processing hundreds of gigabytes of transportation and mobility data",
            "description": """
A critical infrastructure component supporting multiple research and operational projects. This pipeline ensures data quality and enables efficient analysis of massive datasets.

**Pipeline Architecture:**
- Ingestion: High-frequency web scraping and FCD feeds from multiple sources
- Validation: Multi-layer data quality checks and anomaly detection
- Processing: Spatial indexing, temporal aggregation, feature engineering
- Storage: Optimized database schemas for analytical queries
- Output: Clean, curated datasets for modeling and visualization

**Performance Metrics:**
- Processes 136GB+ of raw data efficiently
- 99.9% data quality compliance
- Sub-second query response times
- Handles real-time updates and historical batches

**Quality Framework:**
- Automated validation tests for each data layer
- Anomaly detection and flagging
- Lineage tracking for traceability
- Regular audits and quality reports

**Technologies:**
- Python (pandas, GeoPandas) for data processing
- SQL for structured data management
- Spatial databases (PostGIS) for geographic data
- Cloud infrastructure for scalability
            """
        }
    ],
    "zh": [
        {
            "id": "llm_automation",
            "title": "LLM驱动的GIS测试自动化框架",
            "category": "AI/大语言模型工程",
            "year": "2025",
            "tags": ["CodeLlama-7B", "LoRA/PEFT", "RAG", "GIS测试"],
            "summary": "使用微调大语言模型的端到端GIS测试编写自动化解决方案",
            "description": """
该项目涉及设计和实现一个复杂的AI驱动自动化框架，彻底改革了GIS测试编写流程。该解决方案利用经过微调的CodeLlama-7B模型和LoRA/PEFT优化，实现了35%+的效率提升。

**核心成就：**
- 设计了两阶段微调CodeLlama-7B框架，达到业界最先进水平
- 构建混合RAG系统，结合密集余弦相似度和加权关键词搜索，含OOD校准
- 开发JSON-to-instruction管道，将44000+条GIS记录转换为863条高质量训练数据
- 交付产业级解决方案，目标是减少30%的验证工作量
- 应用于能源和公用事业行业客户，具有可衡量的投资回报率

**技术栈：**
- PyTorch, Hugging Face Transformers, LoRA/PEFT
- FAISS用于RAG索引，JSON数据处理
- Azure云基础设施部署

**影响：**
该自动化解决方案大幅减少了GIS测试规范的手工工作，加快了地理空间应用的上市时间，同时保持高质量标准。
            """
        },
        {
            "id": "mobility_modeling",
            "title": "共享出行用户行为建模系统",
            "category": "数据科学与空间智能",
            "year": "2021-至今",
            "tags": ["潜类模型", "行为分群", "Power BI", "网页爬虫"],
            "summary": "使用高级统计建模的多城市共享出行平台用户行为分析系统",
            "description": """
一个正在进行的博士研究项目，旨在全面理解跨多个城市的共享出行用户行为。该系统采用高级统计模型来识别用户分群和行为模式。

**研究组件：**
- 架构高频网页爬虫系统，从4个大都市收集实时地理定位数据
- 开发潜类选择模型和二项Logit模型用于用户分群和行为预测
- 实现综合数据质量框架，确保统计分析的高保真输入
- 创建交互式Power BI仪表板用于利益相关者沟通和洞察发现
- 分析社经变量和行为变量以预测使用障碍

**数据与规模：**
- 4个主要城市的持续监测
- 每日数千条用户记录
- 多维度行为特征

**交付成果：**
- 发表在顶级交通运输期刊的同行评审论文
- 为出行运营商提供的交互式仪表板
- 为政策制定者和服务提供商提供的可行洞察

**社会影响：**
研究成果为城市出行政策提供依据，帮助服务提供商为多样化用户分群优化服务。
            """
        },
        {
            "id": "accessibility_modeling",
            "title": "基于GPS轨迹的城市可达性时空分析",
            "category": "空间智能与GIS",
            "year": "2018-2021",
            "tags": ["K-means聚类", "DBSCAN", "浮动车数据", "空间分析"],
            "summary": "硕士论文研究，利用136GB浮动车GPS轨迹数据分析城市可达性",
            "description": """
一项综合性研究项目，通过分析大规模GPS轨迹数据来研究城市可达性模式。这项工作展示了大数据技术在理解城市出行和可达性中的强大能力。

**研究范围：**
- 开发了处理136GB浮动车数据(FCD)的端到端数据处理管道
- 将轨迹数据与兴趣点(POI)数据集成，实现全面的空间背景
- 应用先进聚类算法(K-means和DBSCAN)识别可达性分区
- 开发空间可达性模型，融合POI熵度和可靠性约束

**技术创新：**
- 创新方法结合运动数据与空间背景
- 高维时空数据的健壮处理
- 可达性测量中的不确定性量化

**研究成果：**
- 发表在《高级运输期刊》(2021) - 顶级交通运输研究期刊
- 证明了历史轨迹数据如何揭示城市结构和可达性模式
- 方法适用于交通规划、应急反应和位置服务

**实际应用：**
- 城市规划和基础设施开发
- 应急医疗服务优化
- 零售位置分析
- 智慧城市应用
            """
        },
        {
            "id": "data_pipeline",
            "title": "可扩展的交通大数据ETL管道",
            "category": "数据工程",
            "year": "2020-2025",
            "tags": ["Python", "SQL", "数据质量", "136GB+处理"],
            "summary": "处理数百GB交通和出行数据的生产级数据管道",
            "description": """
一个关键的基础设施组件，支持多个研究和运营项目。该管道确保数据质量并实现海量数据集的高效分析。

**管道架构：**
- 数据摄取：来自多个来源的高频网页爬虫和浮动车数据流
- 验证：多层数据质量检查和异常检测
- 处理：空间索引、时间聚合、特征工程
- 存储：针对分析查询优化的数据库模式
- 输出：为建模和可视化准备的干净、精选数据集

**性能指标：**
- 高效处理136GB+原始数据
- 99.9%数据质量合规率
- 子秒级查询响应时间
- 处理实时更新和历史批处理

**质量框架：**
- 每个数据层的自动验证测试
- 异常检测和标记
- 线性跟踪以确保可追溯性
- 定期审计和质量报告

**技术栈：**
- Python(pandas, GeoPandas)进行数据处理
- SQL用于结构化数据管理
- 空间数据库(PostGIS)用于地理数据
- 云基础设施以实现可扩展性
            """
        }
    ]
}

# Premium CSS Styles - Enterprise Design
STYLES = """
<style>
:root {
    --primary: #0066cc;
    --primary-dark: #0052a3;
    --primary-light: #e6f0ff;
    --accent: #00d4aa;
    --accent-dark: #00a884;
    --gray-50: #f9fafb;
    --gray-100: #f3f4f6;
    --gray-200: #e5e7eb;
    --gray-300: #d1d5db;
    --gray-600: #4b5563;
    --gray-700: #374151;
    --gray-900: #111827;
    --text-primary: #0f172a;
    --text-secondary: #64748b;
    --bg-primary: #ffffff;
    --border: #e2e8f0;
    --shadow-sm: 0 1px 2px 0 rgba(0, 0, 0, 0.05);
    --shadow-md: 0 4px 6px -1px rgba(0, 0, 0, 0.1);
    --shadow-lg: 0 10px 15px -3px rgba(0, 0, 0, 0.1);
    --shadow-xl: 0 20px 25px -5px rgba(0, 0, 0, 0.1);
}

* { margin: 0; padding: 0; box-sizing: border-box; }

html { scroll-behavior: smooth; }

body {
    font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', 'Roboto', 'Helvetica Neue', sans-serif;
    color: var(--text-primary);
    background: var(--bg-primary);
    line-height: 1.6;
}

/* Typography */
h1 { font-size: 3.5rem; font-weight: 800; line-height: 1.2; letter-spacing: -0.02em; margin-bottom: 1rem; }
h2 { font-size: 2.2rem; font-weight: 700; line-height: 1.3; margin-bottom: 1.5rem; }
h3 { font-size: 1.3rem; font-weight: 700; margin-bottom: 0.8rem; }
h4 { font-size: 1rem; font-weight: 700; margin-bottom: 0.5rem; color: var(--primary); }

p { line-height: 1.8; color: var(--text-secondary); margin-bottom: 1rem; }

/* Container & Layout */
.container { max-width: 1280px; margin: 0 auto; padding: 0 24px; }

.wrapper { min-height: 100vh; display: flex; flex-direction: column; }

main { flex: 1; }

/* Navigation Bar */
nav {
    background: var(--bg-primary);
    border-bottom: 1px solid var(--border);
    position: sticky;
    top: 0;
    z-index: 1000;
    backdrop-filter: blur(10px);
    background-color: rgba(255, 255, 255, 0.95);
}

.nav-inner {
    display: flex;
    justify-content: space-between;
    align-items: center;
    height: 72px;
    padding: 0 24px;
}

.logo {
    font-size: 1.5rem;
    font-weight: 800;
    color: var(--primary);
    text-decoration: none;
    letter-spacing: -0.5px;
}

.nav-menu {
    display: flex;
    gap: 2.5rem;
    list-style: none;
}

.nav-menu a {
    color: var(--text-secondary);
    text-decoration: none;
    font-weight: 600;
    font-size: 0.95rem;
    transition: color 0.2s;
    position: relative;
}

.nav-menu a:hover { color: var(--primary); }

.lang-toggle {
    background: var(--gray-100);
    border: 1px solid var(--border);
    padding: 0.5rem 1rem;
    border-radius: 6px;
    cursor: pointer;
    font-weight: 600;
    color: var(--primary);
    font-size: 0.85rem;
    transition: all 0.2s;
}

.lang-toggle:hover {
    background: var(--primary-light);
    border-color: var(--primary);
}

/* Hero Section */
.hero {
    padding: 6rem 24px;
    background: linear-gradient(135deg, var(--primary-light) 0%, rgba(0, 212, 170, 0.05) 100%);
}

.hero-content {
    display: grid;
    grid-template-columns: 1fr 1fr;
    gap: 4rem;
    align-items: center;
}

.hero-text h1 {
    background: linear-gradient(135deg, var(--primary) 0%, var(--accent) 100%);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    background-clip: text;
}

.hero-subtitle {
    font-size: 1.3rem;
    color: var(--text-secondary);
    margin: 1rem 0 2rem 0;
    font-weight: 500;
}

.badges-group {
    display: flex;
    gap: 1rem;
    margin: 2rem 0;
    flex-wrap: wrap;
}

.badge {
    display: inline-block;
    background: var(--primary);
    color: white;
    padding: 0.5rem 1.2rem;
    border-radius: 20px;
    font-size: 0.85rem;
    font-weight: 700;
    letter-spacing: 0.5px;
}

.cta-buttons {
    display: flex;
    gap: 1.5rem;
    margin-top: 2.5rem;
}

.btn {
    padding: 0.75rem 1.8rem;
    border-radius: 8px;
    border: none;
    font-weight: 700;
    cursor: pointer;
    transition: all 0.2s;
    font-size: 0.95rem;
    text-decoration: none;
    display: inline-block;
}

.btn-primary {
    background: var(--primary);
    color: white;
}

.btn-primary:hover {
    background: var(--primary-dark);
    transform: translateY(-2px);
    box-shadow: var(--shadow-lg);
}

.btn-secondary {
    background: transparent;
    color: var(--primary);
    border: 2px solid var(--primary);
}

.btn-secondary:hover {
    background: var(--primary-light);
}

.hero-visual {
    display: flex;
    justify-content: center;
    align-items: center;
}

.avatar-ring {
    width: 400px;
    height: 400px;
    border-radius: 50%;
    background: linear-gradient(135deg, var(--primary) 0%, var(--accent) 100%);
    display: flex;
    align-items: center;
    justify-content: center;
    font-size: 180px;
    box-shadow: 0 30px 60px rgba(0, 102, 204, 0.2);
    animation: float 6s ease-in-out infinite;
}

@keyframes float {
    0%, 100% { transform: translateY(0px); }
    50% { transform: translateY(-20px); }
}

/* Section */
section {
    padding: 5rem 24px;
    border-bottom: 1px solid var(--border);
}

section h2 {
    display: flex;
    align-items: center;
    gap: 1rem;
    margin-bottom: 3rem;
}

section h2::before {
    content: '';
    display: inline-block;
    width: 4px;
    height: 2.2rem;
    background: linear-gradient(180deg, var(--primary), var(--accent));
    border-radius: 2px;
}

/* Expertise Grid */
.expertise-grid {
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(380px, 1fr));
    gap: 2rem;
}

.expertise-card {
    background: var(--gray-50);
    border: 1px solid var(--border);
    border-radius: 12px;
    padding: 2rem;
    transition: all 0.3s;
}

.expertise-card:hover {
    border-color: var(--primary);
    box-shadow: var(--shadow-lg);
    transform: translateY(-4px);
}

.expertise-card h3 { color: var(--primary); margin-bottom: 1.5rem; }

.skill-tags {
    display: flex;
    flex-wrap: wrap;
    gap: 0.8rem;
}

.skill-tag {
    background: white;
    border: 1px solid var(--border);
    color: var(--primary);
    padding: 0.5rem 1rem;
    border-radius: 20px;
    font-size: 0.85rem;
    font-weight: 600;
    transition: all 0.2s;
}

.skill-tag:hover {
    background: var(--primary);
    color: white;
    border-color: var(--primary);
}

/* Experience Timeline */
.timeline {
    position: relative;
    padding-left: 2rem;
}

.timeline::before {
    content: '';
    position: absolute;
    left: 0;
    top: 0;
    bottom: 0;
    width: 2px;
    background: linear-gradient(180deg, var(--primary), var(--accent));
}

.timeline-item {
    margin-bottom: 2.5rem;
    position: relative;
}

.timeline-item::before {
    content: '';
    position: absolute;
    left: -14px;
    top: 8px;
    width: 10px;
    height: 10px;
    background: var(--primary);
    border: 3px solid white;
    border-radius: 50%;
    box-shadow: 0 0 0 3px var(--primary-light);
}

.timeline-header {
    display: flex;
    justify-content: space-between;
    align-items: baseline;
    margin-bottom: 0.5rem;
    flex-wrap: wrap;
    gap: 1rem;
}

.timeline-title { font-size: 1.1rem; font-weight: 700; }

.timeline-company { color: var(--primary); font-weight: 600; }

.timeline-period { color: var(--text-secondary); font-size: 0.95rem; }

.timeline-highlights {
    margin-top: 1rem;
    padding-left: 1rem;
}

.timeline-highlights li {
    color: var(--text-secondary);
    margin-bottom: 0.8rem;
    line-height: 1.7;
}

/* Education Grid */
.education-grid {
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(300px, 1fr));
    gap: 2rem;
}

.education-card {
    background: linear-gradient(135deg, var(--primary-light), rgba(0, 212, 170, 0.05));
    border: 1px solid var(--border);
    border-radius: 12px;
    padding: 2.5rem;
}

.education-card h3 { color: var(--primary); margin-bottom: 0.5rem; }

.education-field { color: var(--text-secondary); font-weight: 600; margin-bottom: 1rem; }

.education-meta { display: flex; justify-content: space-between; color: var(--text-secondary); font-size: 0.9rem; }

/* Awards & Publications */
.awards-list, .publications-list {
    list-style: none;
}

.awards-list li, .publications-list li {
    padding: 1.2rem;
    margin-bottom: 1rem;
    background: var(--gray-50);
    border-left: 3px solid var(--primary);
    border-radius: 4px;
    color: var(--text-secondary);
}

.awards-list li strong { color: var(--text-primary); }

/* Projects Grid */
.projects-grid {
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(340px, 1fr));
    gap: 2rem;
}

.project-card {
    background: var(--gray-50);
    border: 1px solid var(--border);
    border-radius: 12px;
    padding: 2rem;
    transition: all 0.3s;
    cursor: pointer;
    display: flex;
    flex-direction: column;
}

.project-card:hover {
    border-color: var(--primary);
    box-shadow: var(--shadow-lg);
    transform: translateY(-6px);
}

.project-header {
    margin-bottom: 1.5rem;
}

.project-title {
    font-size: 1.2rem;
    font-weight: 700;
    color: var(--primary);
    margin-bottom: 0.5rem;
}

.project-category {
    font-size: 0.85rem;
    color: var(--accent);
    font-weight: 600;
}

.project-year {
    font-size: 0.85rem;
    color: var(--text-secondary);
    margin-top: 0.5rem;
}

.project-summary {
    color: var(--text-secondary);
    margin-bottom: 1.5rem;
    flex-grow: 1;
    line-height: 1.6;
}

.project-tags {
    display: flex;
    flex-wrap: wrap;
    gap: 0.5rem;
    margin-bottom: 1.5rem;
}

.project-tag {
    background: white;
    border: 1px solid var(--border);
    color: var(--primary);
    padding: 0.3rem 0.8rem;
    border-radius: 16px;
    font-size: 0.75rem;
    font-weight: 600;
}

.project-cta {
    background: var(--primary);
    color: white;
    border: none;
    padding: 0.7rem 1.5rem;
    border-radius: 6px;
    cursor: pointer;
    font-weight: 600;
    transition: all 0.2s;
    align-self: flex-start;
}

.project-cta:hover {
    background: var(--primary-dark);
    transform: translateY(-2px);
}

/* Modal Styles */
.modal {
    display: none;
    position: fixed;
    z-index: 2000;
    left: 0;
    top: 0;
    width: 100%;
    height: 100%;
    background-color: rgba(0, 0, 0, 0.5);
    backdrop-filter: blur(5px);
    animation: fadeIn 0.3s;
}

@keyframes fadeIn {
    from { opacity: 0; }
    to { opacity: 1; }
}

.modal-content {
    background-color: var(--bg-primary);
    margin: auto;
    padding: 0;
    border-radius: 12px;
    width: 90%;
    max-width: 800px;
    max-height: 90vh;
    overflow-y: auto;
    position: absolute;
    top: 50%;
    left: 50%;
    transform: translate(-50%, -50%);
    box-shadow: var(--shadow-xl);
    animation: slideUp 0.3s;
}

@keyframes slideUp {
    from { transform: translate(-50%, -40%); opacity: 0; }
    to { transform: translate(-50%, -50%); opacity: 1; }
}

.modal-header {
    background: linear-gradient(135deg, var(--primary-light), rgba(0, 212, 170, 0.05));
    padding: 2rem;
    border-bottom: 1px solid var(--border);
    display: flex;
    justify-content: space-between;
    align-items: flex-start;
}

.modal-title {
    flex-grow: 1;
}

.modal-title h2 {
    color: var(--primary);
    margin-bottom: 0.5rem;
}

.modal-meta {
    font-size: 0.9rem;
    color: var(--text-secondary);
}

.close-btn {
    background: none;
    border: none;
    font-size: 2rem;
    font-weight: bold;
    color: var(--text-secondary);
    cursor: pointer;
    transition: color 0.2s;
    padding: 0;
    width: 40px;
    height: 40px;
    display: flex;
    align-items: center;
    justify-content: center;
}

.close-btn:hover {
    color: var(--primary);
}

.modal-body {
    padding: 2rem;
    color: var(--text-secondary);
    line-height: 1.8;
}

.modal-body h3 {
    color: var(--primary);
    margin-top: 1.5rem;
    margin-bottom: 1rem;
}

.modal-body p {
    margin-bottom: 1rem;
}

.modal-body ul {
    margin-left: 2rem;
    margin-bottom: 1rem;
}

.modal-body li {
    margin-bottom: 0.5rem;
}

/* Footer */
footer {
    background: var(--gray-900);
    color: var(--gray-300);
    padding: 3rem 24px;
    text-align: center;
}

footer a { color: var(--accent); text-decoration: none; }

footer a:hover { text-decoration: underline; }

/* Responsive */
@media (max-width: 1024px) {
    .hero-content { grid-template-columns: 1fr; }
    .avatar-ring { width: 300px; height: 300px; font-size: 120px; }
    h1 { font-size: 2.5rem; }
    h2 { font-size: 1.8rem; }
    .projects-grid { grid-template-columns: repeat(auto-fit, minmax(280px, 1fr)); }
}

@media (max-width: 768px) {
    h1 { font-size: 2rem; }
    h2 { font-size: 1.5rem; }
    nav { padding: 0 16px; }
    .nav-menu { gap: 1.5rem; font-size: 0.9rem; }
    .hero { padding: 3rem 16px; }
    .expertise-grid, .education-grid, .projects-grid { grid-template-columns: 1fr; }
    .cta-buttons { flex-direction: column; }
    section { padding: 3rem 16px; }
    .timeline { padding-left: 1rem; }
    .modal-content { width: 95%; max-height: 95vh; }
    .modal-header { padding: 1.5rem; }
    .modal-body { padding: 1.5rem; }
}
</style>
"""

HTML_TEMPLATE = """
<!DOCTYPE html>
<html lang="{{ lang }}">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{{ title }} - Luqi Dong</title>
    <meta name="description" content="{{ description }}">
    {{ styles|safe }}
</head>
<body>
<div class="wrapper">
    <nav>
        <div class="container">
            <div class="nav-inner">
                <a href="/" class="logo">👨‍🎓 Luqi</a>
                <ul class="nav-menu">
                    <li><a href="#expertise">{{ expertise_label }}</a></li>
                    <li><a href="#projects">{{ projects_label }}</a></li>
                    <li><a href="#experience">{{ experience_label }}</a></li>
                    <li><a href="#education">{{ education_label }}</a></li>
                </ul>
                <button class="lang-toggle" onclick="toggleLanguage()">{{ lang_toggle }}</button>
            </div>
        </div>
    </nav>

    <main>
        <!-- Hero Section -->
        <section class="hero">
            <div class="container">
                <div class="hero-content">
                    <div class="hero-text">
                        <h1>{{ name }}</h1>
                        <p class="hero-subtitle">{{ title }}</p>
                        <p>{{ bio }}</p>
                        <div class="badges-group">
                            <span class="badge">🤖 LLM Engineering</span>
                            <span class="badge">📊 Data Science</span>
                            <span class="badge">🗺️ Spatial AI</span>
                        </div>
                        <div class="cta-buttons">
                            <a href="mailto:{{ email }}" class="btn btn-primary">{{ contact_label }}</a>
                            <a href="{{ linkedin }}" target="_blank" class="btn btn-secondary">LinkedIn</a>
                        </div>
                    </div>
                    <div class="hero-visual">
                        <div class="avatar-ring">🚀</div>
                    </div>
                </div>
            </div>
        </section>

        <!-- Expertise Section -->
        <section id="expertise">
            <div class="container">
                <h2>{{ expertise_label }}</h2>
                <div class="expertise-grid">
                    {{ expertise_html|safe }}
                </div>
            </div>
        </section>

        <!-- Projects Section -->
        <section id="projects">
            <div class="container">
                <h2>{{ projects_label }}</h2>
                <div class="projects-grid">
                    {{ projects_html|safe }}
                </div>
            </div>
        </section>

        <!-- Experience Section -->
        <section id="experience">
            <div class="container">
                <h2>{{ experience_label }}</h2>
                <div class="timeline">
                    {{ experience_html|safe }}
                </div>
            </div>
        </section>

        <!-- Education Section -->
        <section id="education">
            <div class="container">
                <h2>{{ education_label }}</h2>
                <div class="education-grid">
                    {{ education_html|safe }}
                </div>
                <h3 style="margin-top: 3rem;">{{ awards_label }}</h3>
                <ul class="awards-list">
                    {{ awards_html|safe }}
                </ul>
                <h3 style="margin-top: 3rem;">{{ publications_label }}</h3>
                <ul class="publications-list">
                    {{ publications_html|safe }}
                </ul>
                <h3 style="margin-top: 3rem;">{{ patents_label }}</h3>
                <ul class="publications-list">
                    {{ patents_html|safe }}
                </ul>
            </div>
        </section>
    </main>

    <footer>
        <div class="container">
            <p>Made with ❤️ by Luqi Dong | © 2026 | 
                <a href="https://github.com/rockyistt/personal-website" target="_blank">GitHub</a>
            </p>
        </div>
    </footer>

    <!-- Project Modals -->
    {{ project_modals|safe }}
</div>

<script>
function toggleLanguage() {
    const currentLang = document.documentElement.lang;
    const newLang = currentLang === 'en' ? 'zh' : 'en';
    window.location.href = '/?lang=' + newLang;
}

function openModal(projectId) {
    const modal = document.getElementById('modal-' + projectId);
    if (modal) {
        modal.style.display = 'block';
        document.body.style.overflow = 'hidden';
    }
}

function closeModal(projectId) {
    const modal = document.getElementById('modal-' + projectId);
    if (modal) {
        modal.style.display = 'none';
        document.body.style.overflow = 'auto';
    }
}

// Close modal when clicking outside
window.onclick = function(event) {
    if (event.target.classList.contains('modal')) {
        event.target.style.display = 'none';
        document.body.style.overflow = 'auto';
    }
}
</script>
</body>
</html>
"""

def get_language():
    """Get current language from request"""
    return request.args.get('lang', 'en')

def render_content(lang):
    """Render page content based on language"""
    is_en = lang == 'en'
    
    # Labels
    labels = {
        'expertise': 'Core Competencies' if is_en else '核心能力',
        'projects': 'Featured Projects' if is_en else '特色项目',
        'experience': 'Professional Experience' if is_en else '工作经验',
        'education': 'Education & Awards' if is_en else '教育与获奖',
        'awards': 'Awards' if is_en else '获奖',
        'publications': 'Publications' if is_en else '发表论文',
        'patents': 'Patents' if is_en else '授权专利',
        'contact': 'Get in Touch' if is_en else '联系我',
        'learn_more': 'Learn More' if is_en else '了解详情',
        'lang_toggle': '中文' if is_en else 'English',
        'title': PROFILE['title_en'] if is_en else PROFILE['title_zh'],
        'description': 'Professional portfolio of Luqi Dong, LLM Engineer and Researcher' if is_en else '董鲁祺的专业作品集，大模型工程师和研究员',
    }
    
    # Expertise HTML
    expertise_data = EXPERTISE['en'] if is_en else EXPERTISE['zh']
    expertise_html = ''.join([
        f"""<div class="expertise-card">
            <h3>{item['category']}</h3>
            <div class="skill-tags">
                {''.join([f'<span class="skill-tag">{skill}</span>' for skill in item['skills']])}
            </div>
        </div>""" for item in expertise_data
    ])
    
    # Experience HTML
    experience_data = EXPERIENCES['en'] if is_en else EXPERIENCES['zh']
    experience_html = ''.join([
        f"""<div class="timeline-item">
            <div class="timeline-header">
                <div>
                    <div class="timeline-title">{exp['title']}</div>
                    <div class="timeline-company">{exp['company']}</div>
                </div>
                <div class="timeline-period">{exp['period']}</div>
            </div>
            <ul class="timeline-highlights">
                {''.join([f'<li>{h}</li>' for h in exp['highlights']])}
            </ul>
        </div>""" for exp in experience_data
    ])
    
    # Education HTML
    education_data = EDUCATION['en'] if is_en else EDUCATION['zh']
    education_html = ''.join([
        f"""<div class="education-card">
            <h3>{edu['school']}</h3>
            <div class="education-field">{edu['degree']} in {edu['field']}</div>
            <div class="education-meta">
                <span>{edu['year']}</span>
                <span>{edu['location']}</span>
            </div>
        </div>""" for edu in education_data
    ])
    
    # Awards HTML
    awards_data = AWARDS['en'] if is_en else AWARDS['zh']
    awards_html = ''.join([f'<li><strong>✨</strong> {award}</li>' for award in awards_data])
    
    # Projects HTML
    projects_data = PROJECTS['en'] if is_en else PROJECTS['zh']
    projects_html = ''.join([
        f"""<a href="/project/{proj['id']}?lang={lang}" style="text-decoration: none; color: inherit; display: block;">
            <div class="project-card" style="cursor: pointer;">
                <div class="project-header">
                    <div class="project-title">{proj['title']}</div>
                    <div class="project-category">{proj['category']}</div>
                    <div class="project-year">{proj['year']}</div>
                </div>
                <p class="project-summary">{proj['summary']}</p>
                <div class="project-tags">
                    {''.join([f'<span class="project-tag">{tag}</span>' for tag in proj['tags']])}
                </div>
                <button class="project-cta" style="pointer-events: none;">{labels['learn_more']}</button>
            </div>
        </a>""" for proj in projects_data
    ])
    
    # Project Modals HTML
    project_modals = ''.join([
        f"""<div id="modal-{proj['id']}" class="modal">
            <div class="modal-content">
                <div class="modal-header">
                    <div class="modal-title">
                        <h2>{proj['title']}</h2>
                        <div class="modal-meta">
                            <span>{proj['category']}</span> • <span>{proj['year']}</span>
                        </div>
                    </div>
                    <button class="close-btn" onclick="closeModal('{proj['id']}')">&times;</button>
                </div>
                <div class="modal-body">
                    {proj['description']}
                </div>
            </div>
        </div>""" for proj in projects_data
    ])
    
    # Publications HTML
    publications_data = PUBLICATIONS['en'] if is_en else PUBLICATIONS['zh']
    publications_html = ''.join([
        f"""<li>
            <strong>📄 {pub['title']}</strong><br>
            {f'<em>{pub["journal"]}</em>' if 'journal' in pub else f'<em>{pub.get("conference", "")}</em>'} ({pub['year']})<br>
            {f'<a href="{pub["doi"]}" target="_blank" style="color: var(--accent); font-size: 0.9rem;">DOI Link</a>' if 'doi' in pub else (f'📍 {pub.get("location", "")}' if 'location' in pub else (f'Status: {pub.get("status", "")}' if 'status' in pub else ''))}
        </li>""" for pub in publications_data
    ])
    
    # Patents HTML
    patents_data = PATENTS['en'] if is_en else PATENTS['zh']
    patents_html = ''.join([
        f"""<li>
            <strong>🏆 {patent['title']}</strong><br>
            <em>Patent {patent['number']}</em> | Issued: {patent['date']}
        </li>""" for patent in patents_data
    ])
    
    return {
        'lang': lang,
        'name': PROFILE['name_en'] if is_en else PROFILE['name_zh'],
        'title': labels['title'],
        'description': labels['description'],
        'bio': PROFILE_BIO['en'] if is_en else PROFILE_BIO['zh'],
        'email': PROFILE['email'],
        'linkedin': PROFILE['linkedin'],
        'expertise_label': labels['expertise'],
        'experience_label': labels['experience'],
        'education_label': labels['education'],
        'projects_label': labels['projects'],
        'awards_label': labels['awards'],
        'publications_label': labels['publications'],
        'patents_label': labels['patents'],
        'contact_label': labels['contact'],
        'lang_toggle': labels['lang_toggle'],
        'expertise_html': expertise_html,
        'experience_html': experience_html,
        'education_html': education_html,
        'awards_html': awards_html,
        'publications_html': publications_html,
        'patents_html': patents_html,
        'projects_html': projects_html,
        'project_modals': project_modals,
        'styles': STYLES,
    }

@app.route("/")
def home():
    lang = get_language()
    context = render_content(lang)
    return render_template_string(HTML_TEMPLATE, **context)

@app.route("/project/<project_id>")
def project_detail(project_id):
    """Display project detail page"""
    lang = request.args.get('lang', 'en')
    is_en = lang == 'en'
    
    # Get all projects
    all_projects = PROJECTS['en'] if is_en else PROJECTS['zh']
    
    # Find the matching project
    project = None
    for proj in all_projects:
        if proj['id'] == project_id:
            project = proj
            break
    
    if not project:
        return "Project not found", 404
    
    # Create project detail page
    detail_html = f"""
    <!DOCTYPE html>
    <html lang="{lang}">
    <head>
        <meta charset="UTF-8">
        <meta name="viewport" content="width=device-width, initial-scale=1.0">
        <title>{project['title']} - Luqi Dong</title>
        <style>
            {STYLES}
        </style>
    </head>
    <body>
        <nav class="navbar">
            <div class="nav-inner">
                <a href="/?lang={lang}" class="logo">👨‍🎓 Luqi</a>
                <button class="lang-toggle" onclick="toggleLanguage()">{'中文' if is_en else 'English'}</button>
            </div>
        </nav>

        <main style="padding-top: 80px;">
            <div class="container">
                <a href="/?lang={lang}#projects" style="color: var(--primary); margin-bottom: 2rem; display: inline-block;">← Back to Projects</a>
                
                <div style="border-left: 4px solid var(--primary); padding-left: 2rem; margin: 2rem 0;">
                    <div style="font-size: 0.9rem; color: var(--text-secondary); margin-bottom: 0.5rem;">
                        {project['category']} • {project['year']}
                    </div>
                    <h1 style="color: var(--primary); margin-bottom: 1rem;">{project['title']}</h1>
                    
                    <div style="display: flex; gap: 1rem; flex-wrap: wrap; margin: 1.5rem 0;">
                        {f'<a href="{project["github_link"]}" target="_blank" style="background: var(--primary); color: white; padding: 0.7rem 1.5rem; border-radius: 6px; text-decoration: none;">GitHub</a>' if project.get('github_link') else ''}
                        {f'<a href="{project["paper_link"]}" target="_blank" style="background: var(--primary); color: white; padding: 0.7rem 1.5rem; border-radius: 6px; text-decoration: none;">论文/Paper</a>' if project.get('paper_link') else ''}
                        {f'<a href="{project["demo_link"]}" target="_blank" style="background: var(--primary); color: white; padding: 0.7rem 1.5rem; border-radius: 6px; text-decoration: none;">Demo</a>' if project.get('demo_link') else ''}
                    </div>
                </div>

                <div style="margin: 3rem 0;">
                    <h2 style="color: var(--primary); margin-bottom: 1rem;">{"关键成就" if not is_en else "Key Achievements"}</h2>
                    <ul style="margin-left: 2rem;">
                        {''.join([f'<li style="margin-bottom: 0.8rem; color: var(--text-secondary);">{ach}</li>' for ach in project.get('key_achievements', [])])}
                    </ul>
                </div>

                <div style="background: var(--gray-50); padding: 2rem; border-radius: 12px; margin: 3rem 0;">
                    <h2 style="color: var(--primary); margin-bottom: 1rem;">{"项目描述" if not is_en else "Project Description"}</h2>
                    <div style="color: var(--text-secondary); line-height: 1.8; white-space: pre-wrap;">
                        {project['description']}
                    </div>
                </div>

                <div style="display: flex; flex-wrap: wrap; gap: 0.8rem; margin: 2rem 0;">
                    {' '.join([f'<span style="background: var(--primary-light); color: var(--primary); padding: 0.5rem 1rem; border-radius: 20px; font-size: 0.9rem;">{tag}</span>' for tag in project.get('tags', [])])}
                </div>
            </div>
        </main>

        <footer style="text-align: center; padding: 3rem; color: var(--text-secondary); border-top: 1px solid var(--border); margin-top: 5rem;">
            <p>© 2024 Luqi Dong. All rights reserved.</p>
        </footer>

        <script>
            function toggleLanguage() {{
                const currentLang = "{lang}";
                const newLang = currentLang === 'en' ? 'zh' : 'en';
                window.location.href = '/project/{project_id}?lang=' + newLang;
            }}
        </script>
    </body>
    </html>
    """
    
    return detail_html

@app.route("/health")
def health():
    return {"status": "ok"}, 200
