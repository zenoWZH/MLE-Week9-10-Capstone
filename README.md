# Week 9-10: Capstone Project

**Machine Learning Engineer in Generative AI Era - Professional Homework Repository**

Build a complete, production-ready AI research assistant integrating all components from Weeks 2-8.

---

## Overview

### What You'll Build

Complete research assistant with:
- **Voice Interface** (Week 3: ASR + TTS)
- **Document Processing** (Week 2: OCR)
- **RAG System** (Week 4: arXiv papers)
- **Hybrid Search** (Week 5: Dense + Sparse)
- **Function Calling** (Week 6: Tools)
- **Fine-tuned LLM** (Week 7: Domain adaptation)
- **Reward Model** (Week 8: Preference alignment)
- **Notion Integration** for session persistence
- **Gradio Demo** for user interface
- **FastAPI Deployment** for production

### Why This Matters

This capstone integrates everything you've learned into a deployable, demo-ready research assistant suitable for portfolios and real-world use.

### Time Estimate

- **Core Integration:** 15-20 hours
- **Polish & Demo:** 5-8 hours
- **Total:** 20-28 hours

---

## Learning Objectives

1. **✓ Integrate All Components** (Weeks 2-8)
2. **✓ Build Gradio UI** for demonstrations
3. **✓ Deploy with FastAPI** for production
4. **✓ Session Management** with persistence
5. **✓ Create Demo Video** for portfolio
6. **✓ Document Architecture** comprehensively

---

## Installation

```bash
cd Week9_Homework
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
# Configure all API keys in .env
```

---

## Repository Structure

```
Week9_Homework/
├── notebooks/              # 8 integration notebooks
├── src/                    # Complete agent modules
├── outputs/                # Deliverables & demo
├── data/                   # All indexed data
└── docs/                   # Architecture docs
```

---

## Assignment Structure

### Notebook 00: System Integration Test (2 hours)
- Verify all Week 2-8 components
- Test end-to-end pipeline
- Identify integration issues

### Notebook 01: Voice + RAG Integration (3 hours)
- Voice query → RAG retrieval → Voice response
- Test with research questions
- Measure latency

### Notebook 02: Complete Agent Pipeline (3 hours)
- OCR → Hybrid Search → Function Calling
- Multi-step reasoning workflows
- Error handling

### Notebook 03: Gradio Interface (3 hours)
- Build demo UI
- Voice input/output
- Document upload
- Search interface

### Notebook 04: Session Management (2 hours)
- Persistent conversations
- User profiles
- History tracking

### Notebook 05: Notion Integration (2 hours)
- Sync sessions to Notion
- Save research notes
- Track queries

### Notebook 06: Deployment (3 hours)
- FastAPI production server
- Docker containerization
- Cloud deployment prep

### Notebook 07: Demo & Portfolio (3 hours)
- Record demo video
- Create presentation
- Write case study
- Portfolio integration

---

## Deliverables

### 1. Complete Research Agent (`research_agent_demo.md`) - 25%
- Architecture diagram
- Component integration
- Demo scenarios (10+)
- Performance metrics

### 2. Gradio Demo (`demo_interface/`) - 20%
- Working Gradio app
- Voice interface
- Document upload
- Search capabilities

### 3. Deployment Guide (`deployment_guide.md`) - 15%
- FastAPI setup
- Docker configuration
- Cloud deployment steps
- Monitoring setup

### 4. Demo Video (5-10 minutes) - 20%
- System overview
- Live demonstrations
- Feature showcase
- Technical walkthrough

### 5. Technical Report (`technical_report.md`) - 15%
- Architecture decisions
- Integration challenges
- Performance analysis
- Future improvements

### 6. Portfolio Case Study (`portfolio_case_study.md`) - 5%
- Project summary
- Key achievements
- Technologies used
- Results & impact

---

## Grading Rubric

**Total Points: 100**

| Component | Points | Criteria |
|-----------|--------|----------|
| Integration Quality | 25 | All weeks working together |
| Gradio Demo | 15 | Polished, functional UI |
| Voice Interface | 10 | ASR + TTS working |
| RAG Performance | 10 | Accurate retrieval |
| Function Calling | 10 | Tools working properly |
| Deployment | 10 | Production-ready |
| Demo Video | 10 | Professional quality |
| Documentation | 10 | Comprehensive & clear |

---

## Getting Started

### Week 1: Integration (10 hours)
1. Complete notebooks 00-02
2. Test all components together
3. Fix integration issues
4. Optimize performance

### Week 2: UI & Demo (10 hours)
1. Complete notebooks 03-05
2. Build Gradio interface
3. Implement session management
4. Add Notion sync

### Week 3: Deployment & Polish (8 hours)
1. Complete notebooks 06-07
2. Deploy to production
3. Record demo video
4. Create deliverables

---

## System Architecture

```
┌─────────────────────────────────────────────────────┐
│                   User Interface                    │
│  (Gradio UI / Voice Input / FastAPI Endpoints)      │
└─────────────────────────────────────────────────────┘
                        ↓
┌─────────────────────────────────────────────────────┐
│              Session Manager & Router               │
│        (Context, History, Tool Selection)           │
└─────────────────────────────────────────────────────┘
          ↓              ↓              ↓
┌────────────────┐ ┌──────────────┐ ┌─────────────┐
│  Voice Agent   │ │  RAG System  │ │   Tools     │
│  (Week 3)      │ │  (Week 4-5)  │ │  (Week 6)   │
│  - ASR         │ │  - Dense     │ │  - arXiv    │
│  - TTS         │ │  - Sparse    │ │  - Calc     │
│  - Memory      │ │  - Hybrid    │ │  - Wiki     │
└────────────────┘ └──────────────┘ └─────────────┘
          ↓              ↓              ↓
┌─────────────────────────────────────────────────────┐
│              Document Processing                     │
│  (Week 2: OCR, PDF Extraction, Chunking)            │
└─────────────────────────────────────────────────────┘
          ↓              ↓              ↓
┌────────────────┐ ┌──────────────┐ ┌─────────────┐
│  Fine-tuned    │ │ Reward Model │ │   Data      │
│  LLM (Week 7)  │ │  (Week 8)    │ │   Store     │
└────────────────┘ └──────────────┘ └─────────────┘
```

---

## Success Criteria

Your capstone is successful when:
- ✓ All Weeks 2-8 components integrated
- ✓ Voice queries return accurate RAG results
- ✓ Tools execute successfully
- ✓ Gradio demo is smooth and responsive
- ✓ Sessions persist across interactions
- ✓ Deployed and accessible via API
- ✓ Demo video showcases all features
- ✓ Documentation is comprehensive

---

## Portfolio Impact

This capstone project demonstrates:
- **Full-Stack AI Development** (data → model → deployment)
- **System Integration** skills
- **Production Engineering** capabilities
- **User Interface** design
- **Documentation** and presentation

Perfect for:
- Job applications (MLE, AI Engineer roles)
- GitHub portfolio
- LinkedIn showcase
- Technical interviews

---

## Resources

### Documentation
- All previous weeks' READMEs
- FastAPI deployment docs
- Gradio tutorials
- Docker guides

### Tools
- Gradio: https://www.gradio.app/
- FastAPI: https://fastapi.tiangolo.com/
- Docker: https://docs.docker.com/

---

**Questions? Issues? Need Help?**

- 📧 Email: [instructor@course.edu]
- 💬 Discussion Forum: [Link]
- 🏢 Office Hours: [Schedule]

---

**Version:** 1.0.0  
**Last Updated:** [Date]  
**Maintained by:** Course Staff

---

## 🎓 Congratulations!

You've completed the MLE in Generative AI Era course! Your research assistant represents:
- **10 weeks** of intensive learning
- **100+ hours** of development
- **8 major components** integrated
- **Production-ready** AI system

**Your achievement showcases mastery of:**
- Document processing & OCR
- Voice interfaces (ASR/TTS)
- Vector search & RAG
- Hybrid retrieval systems
- Function calling & tools
- Fine-tuning & alignment
- System integration
- Production deployment

**Well done! 🚀**
