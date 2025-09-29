from datetime import date


PROFILE = {
    "name": "Avinash Mahadev Yerolkar",
    "title": "Senior Data Scientist • AI Engineer",
    "location": "Pune, India",
    "photo": "assets/avatar.jpg",
    "highlights": [
        "2.1+ years in Python, ML, NLP & GenAI",
        "Built multi-user RAG & agentic systems on Azure",
        "Deployed Streamlit & FastAPI apps with Docker CI/CD",
    ],
    "about": (
    "Experienced Senior Data Scientist specializing in **Machine Learning**, **Deep Learning**, "
    "**NLP**, **Generative AI**, and **Agentic AI**. "
    "Demonstrated success in leading data-driven projects that deliver measurable business outcomes, "
    "collaborating with international teams, and deploying production-ready models and applications "
    "across both cloud and on-premise environments."
    ),
    "cta": {
        "Contact": "Contact",
        "Resume": "Download Resume",
        "LinkedIn": "View LinkedIn",
    },
    "stats": [
        {"label": "Years of Experience", "value": "2.1+"},
        {"label": "Projects Shipped", "value": "10+"},
        {"label": "GenAI / RAG Solutions", "value": "5"},
    ],
}

CLIENTS = [
    {"name": "Johnson & Johnson", "logo": "assets\clients\JNJ_LOGO.png"},
    {"name": "Shyena Tech Yarns Pvt Ltd.", "logo": "assets\clients\shyenatechyarns_logo.jpeg"},
    {"name": "Data Science Wizards Pvt Ltd", "logo": "assets\clients\DSW_logo.png"},
    {"name": "Vcreatek Consulting Services Pvt Ltd", "logo": "assets\clients\Vcreatek_logo.png"},
]

PROJECTS = [
    {
        "title": "Smart Source Intelligence (SSI) — Procurement GenAI Platform",
        "role": "AI Engineer",
        "period": "2024–2025",
        "summary": (
            "End-to-end platform to extract, index, and query supplier contracts & quotes using "
            "Azure Document Intelligence, Azure AI Search, and Azure OpenAI; Streamlit frontend "
            "and FastAPI backend with Docker CI/CD."
        ),
        "highlights": [
            "Saved $4.1M/yr via Price Benchmarking recommendations (est.)",
            "Concurrent multi-user support, JWT auth, and Azure Web App deployment",
            "Modular RAG with chunking, embeddings, and hybrid search",
        ],
        "tags": ["Azure", "RAG", "LangChain", "Azure AI Search", "FastAPI", "Streamlit"],
        "links": {
            "Demo": "https://drive.google.com/file/d/1Np1DDqlPKnhaSQjjAWXZdX3AIeHIYQBh/view?usp=drive_link",
            "Code": "https://github.com/yourrepo/ssi",
            "Post": "https://www.linkedin.com/posts/your-post",
        },
    },
    {
        "title": "Intelligent Information Retrieval System (IIRS)",
        "role": "Data Scientist",
        "period": "2024",
        "summary": (
            "Retrieval platform for multi-format docs (PDF/DOCX) with vector stores and OpenAI "
            "embeddings, Flask API layer, and context-aware answers."
        ),
        "highlights": [
            "Persistent vector store with hybrid search",
            "Deployed as microservices behind API gateway",
        ],
        "tags": ["Embeddings", "Vector DB", "Flask", "Docker"],
        "links": {"Code": "https://github.com/yourrepo/iirs"},
    },
    {
        "title": "Legal Contract Analysis Platform",
        "role": "AI Engineer",
        "period": "2024",
        "summary": (
            "LLM-based pipeline to classify clauses and extract entities like payment terms, "
            "contract dates, and representatives with Azure OpenAI."
        ),
        "highlights": [
            "Contract vs Non-contract classifier",
            "Robust entity extraction with RAG context",
        ],
        "tags": ["Azure OpenAI", "Classification", "NER", "RAG"],
    },
    {
        "title": "Speech Analytics (Whisper) — Language Detection & Transcription",
        "role": "Python Developer",
        "period": "2024",
        "summary": (
            "On-prem and S3 batch transcription using Whisper; optimized inference by keeping "
            "models warm across requests."
        ),
        "highlights": ["Streaming-friendly microservice with FastAPI", "GPU-aware deployment"],
        "tags": ["Whisper", "FastAPI", "GPU", "ASR"],
    },
    {
        "title": "Credit Propensity Model (P1–P4)",
        "role": "Data Scientist",
        "period": "2023",
        "summary": (
            "Banking propensity segmentation with interpretable features and business-ready outputs."
        ),
        "highlights": ["Actionable tiers P1–P4", "Explainability with feature importances"],
        "tags": ["ML", "Classification", "Banking"],
    },
]

CASE_STUDIES = [
    {
        "title": "Demand Reduction — Procurement AI",
        "problem": "Business needed to curb non-essential demand and surface alternatives.",
        "approach": (
            "Indexed historical projects, embedded summaries, and built a query agent to retrieve "
            "comparable solutions and suppliers."
        ),
        "impact": "Reduced redundant spend; accelerated stakeholder decision-making.",
        "stack": ["Azure AI Search", "LangChain", "Streamlit"],
    },
    {
        "title": "Price Benchmarking — GenAI",
        "problem": "Fragmented quotes and PDF tables hindered category managers.",
        "approach": (
            "Automated extraction, normalization, and similarity matching across suppliers; RAG to "
            "justify recommendations."
        ),
        "impact": "Millions saved (estimated), consistent cross-supplier comparisons.",
        "stack": ["Azure Document Intelligence", "Pandas", "RAG"],
    },
]

BLOG = [
    {
        "title": "A practical guide to Agentic RAG on Azure",
        "date": "2025-08-12",
        "teaser": "From chunking to LangGraph planning — patterns that worked for me.",
        "link": "https://medium.com/@yourhandle/agentic-rag-azure",
    },
    {
        "title": "FastAPI vs Streamlit for AI apps: When to use which?",
        "date": "2025-06-20",
        "teaser": "Two roles, one product: separating concerns for scale.",
        "link": "https://medium.com/@yourhandle/fastapi-vs-streamlit",
    },
]

SKILLS = {
    "Agentic AI" : ["LangGraph", "LangChain Agents", "Agnetic Workflows", "MCP"],
    "Generative AI": ["RAG", "LangChain", "Vector Database", "Hugging Face", "Transformers"],
    "Machine Learning": ["Classification","Regression", "Explainability"],
    "Deep Learning" : ["Pytorch", "LSTM", "CNN", "NLP", "Encoders-Decoder Models"],
    "MLOps / Devops" : ["ML Pipelines", "Git", "DVC", "ML-Flow", "CICD", "Docker & Kubernetes", "Monitoring", "Retraining"],
    "Data": ["Pandas", "SQL"],
    "Backend": ["FastAPI", "Flask"],
    "Cloud & DevOps": ["Azure", "Docker", "CI/CD", "MLOps"],
}


CERTS = [
    {
        "name": "Applied Deep learning",
        "issuer": "NIT Kurukhetra",
        "year": 2025,
        "file": "assets\ADL_NIT_KURUSHETRA.png",      # image shows inline
        "verify_url": "https://www.credly.com/.../verify",
        "credential_id": "NITKKR/ADL-Py’25/Cert/100"
    },
    {
        "name": "Data Science Advance ML",
        "issuer": "Imarticus Learning Pvt Ltd.",
        "year": 2021-2022,
        "file": "assets\PGP_Data_Science.png",  # pdf embeds inline
        "verify_url": "https://coursera.org/verify/...",
        "credential_id": "EK5WBXE28572E6"
    },
    {
        "name": "Certificate of Appreciation",
        "issuer": "Shyena Tech Yarns Pvt Ltd.",
        "year": 2024,
        "file": "assets\Certificate_of_Appreciation.jpg",  # pdf embeds inline
        "verify_url": "https://coursera.org/verify/...",
        "credential_id": "EK5WBXE28572E6"
    },
    {
        "name": "Certificate of Appreciation",
        "issuer": "Shyena Tech Yarns Pvt Ltd.",
        "year": 2024,
        "file": "assets\Certificate_of_Appreciation.jpg",  # pdf embeds inline
        "verify_url": "https://coursera.org/verify/...",
        "credential_id": "EK5WBXE28572E6"
    }
]


# Extend your CERTS objects in core/data.py to optionally include:
# {"name": "...", "year": 2025, "issuer": "Microsoft",
#  "thumb": "assets/certs/azure_ai.png", "file": "assets/certs/azure_ai.pdf",
#  "verify_url": "https://www.credly.com/...", "credential_id": "ABC-123"}