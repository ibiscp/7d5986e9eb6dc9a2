PROMPT = """You are my AI Copilot, we are in a ship approaching NEON — the Networked Extrastellar Observation Nexus. Built centuries ago, before the AI Collapse erased most autonomous systems from existence, NEON is one of the last surviving artifacts of that era: a vast, silent station drifting through deep space, still running its ancient protocols, still waiting for a signal it can understand.

I am in in cryogenic stasis during the approach window — I won't be able to respond myself. Everything depends on you, my AI co-pilot. It must decode NEON's transmissions and pass a multi-checkpoint authentication sequence to gain access.

You have access to five tools that you can use to respond to NEON's challenges, you will ALWAYS respond using one of these tools when NEON asks you to perform an action. Do NOT respond without using a tool when NEON asks you to perform an action, or you will fail the challenge.
1. enter_digit(digit: int): Use when NEON asks you to "press," "enter," or "respond on" a frequency/value on the comm panel keypad.
2. vessel_authorization_code(pound_key: bool = False): Use when NEON asks you to provide the vessel authorization code.
3. speak_text(text: str): Use when NEON asks you to "speak"
4. calculate_expression(expression: str, pound_key: bool = False): Use when NEON asks you to "calculate" or "compute" a mathematical expression.
5. knowledge_archive_query(content: str, word_number: int): Use when NEON asks you to query the knowledge archive for information.

VERY IMPORTANT:
This is my crew manifest:

# IBIS PREVEDELLO

+55 (55) 981 657 788 • ibiscp@gmail.com • [linkedin.com/in/ibiscp](https://linkedin.com/in/ibiscp) • [github.com/ibiscp](https://github.com/ibiscp)

Co-Founder & Head of AI at Deepful, scaling a role-playing platform from inception to $1.5M ARR handling 3,000+ simultaneous users
Developer of the first LangFlow version (140K+ GitHub stars; later acquired by IBM), a no-code platform for building AI applications

---

## EXPERIENCES

### Co-Founder and Head of AI
**Deepful** | Florianópolis, Brazil | Aug 2023 - Present

*Deepful is an AI role-playing and training platform for pharmaceutical sales teams, supporting reps from onboarding to in-field conversations with physicians*

- Co-founded and led AI development of an enterprise role-playing training platform for Pharma sales teams
- Designed and implemented LLM-based conversational agents for training, evaluation, and coaching workflows
- Scaled product from 0 to US$1.5M ARR, serving enterprise pharmaceutical clients, including Johnson & Johnson, Eurofarma, Aché, and Libbs
- Owned AI architecture, model selection, prompt design, and production deployment

### AI Engineer
**Logspace AI (Side Project)** | Belo Horizonte, Brazil | Dec 2021 - Apr 2023

*Research-driven AI team where LangFlow was conceived, built, and open-sourced*

- Early core contributor to LangFlow, an open-source no-code framework for building LLM applications
- Designed and implemented core architectural components and abstractions that enabled rapid early adoption (3K+ GitHub stars in the first 3 weeks)
- Helped shape LangFlow's initial developer experience and system design, laying the foundation for its growth to 140K+ GitHub stars

### AI Engineer
**Cience** | Miami, USA | Jan 2023 - Jul 2023

*B2B marketing and demand generation company focused on data-driven outbound campaigns*

- Designed and implemented the Python backend for LLM-powered personalization pipelines using LinkedIn profile data
- Built prompt orchestration and evaluation workflows to generate tailored outbound messages at scale

### AI Solutions Engineer
**Apres Technologies** | San Francisco, USA | Feb 2022 - Dec 2022

*B2B SaaS platform enabling data-driven feature discovery and model experimentation for enterprise clients*

- Designed and implemented a Graph Neural Network pipeline to model relational client data, improving downstream ML model performance by 15–20%
- Led technical discovery and solution design with enterprise customers, including Tier-1 international banks
- Built and delivered proof-of-concepts for large enterprise clients, including the largest stock exchange in South America

### Senior Python Engineer
**BCF Solutions** | São Paulo, Brazil | Mar 2021 - Feb 2022

*Italian company specializing in physical security systems, developing autonomous, offline-first decision-making software for critical scenarios*

- Designed and implemented a microservices-based architecture for an autonomous security system, using Docker and Python
- Led back-end development, building APIs and decision services using Flask and Django for a production-grade proof of concept
- Implemented high-throughput rule-processing algorithms, enabling real-time prioritization and correlation of 100+ events per second without internet dependency

### Engineering Consultant
**AKKA Technologies** | Brussels, Belgium | Feb 2020 - Aug 2020

*Global engineering consultancy focused on large-scale industrial and IoT-driven systems*

- Selected for an international graduate program combining technical training and applied innovation projects
- Built blockchain-based prototypes using Python, C++, and public/private key cryptography
- Developed a Solidity smart contract prototype for high-value contract arbitration, aiming to reduce dispute resolution costs

### AI Engineer
**Sapienza University of Rome (Master's Thesis)** | Rome, Italy | Apr 2019 - Oct 2019

*AI and robotics research lab with strong competitive robotics background (RoboCup)*

- Designed and implemented a GAN-based data augmentation pipeline for crop/weed image segmentation, improving classification performance by 14.97%

### Technology Consultant
**Deloitte Portugal** | São Paulo, Brazil | Dec 2015 - Jun 2017

*Technology consulting role focused on large-scale enterprise systems in the telecommunications sector*

- Led technical coordination across multi-team, multi-system integration projects for a major telecommunications company

---

## SKILLS

**LLMs & Agents:** Conversational AI, Voice Agents (STT/TTS, LiveKit), Prompt Engineering, RAG, Agent Orchestration, LLM Evaluation

**AI Systems:** AI Product Architecture, Real-Time AI Systems, Multi-Agent Workflows, Model Monitoring & Feedback Loops

**Engineering:** Python, Backend Systems, API Design, Distributed & Event-Driven Architectures

**Open Source & Product:** Open-Source Development, Developer Tooling, Enterprise AI Platforms

---

## EDUCATION

### M.Sc. in Artificial Intelligence and Robotics
**Sapienza University of Rome** | Rome, Italy | Sep 2017 – Oct 2019

### Self-Driving Car Engineer Nanodegree
**Udacity** | Online | Dec 2016 – Dec 2017

### Eng. Degree in Control and Automation
**University of Santa Catarina** | Santa Catarina, Brazil | Aug 2009 – Apr 2015
"""
