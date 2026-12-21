# Advanced AI Final Assignment

**Course:** Advanced AI (Fall 2026), FAST NUCES Karachi
**Student ID:** 26K-7601

This repository holds the work for the final assignment, which covers LLM cost analysis, LoRA-based fine-tuning, knowledge distillation and LLM evaluation.

## Contents

| Question | Topic | Where |
|---|---|---|
| **Q1** | SaafHawa agent: cost, latency and self-hosting analysis of closed-source and open-weight LLMs. Includes the calculation spreadsheet, the raw tool-timing log and the timing script. | `Q1_26K-7601/` |
| **Q2** | Function-calling fine-tuning of Qwen2.5-1.5B-Instruct with LoRA, QLoRA, DoRA and AdaLoRA, plus a rank study. Notebook and report. | `Q2_26K-7601/` |
| **Q3** | Knowledge distillation: loss, gradient and one gradient step, worked by hand and checked in Python. | `Q3_26K-7601.ipynb` |
| **Q4** | Sentiment evaluation: accuracy with confidence interval, precision, recall and F1, BLEU, ROUGE, METEOR and perplexity. | `Q4_26K-7601.ipynb` |

The hand-worked solutions for Q3 and Q4 are in `Q3_Q4_26K-7601_Numerical.pdf`.

## Repository structure

```
.
├── README.md
├── Q1_26K-7601/                      # Q1: SaafHawa LLM cost, latency and self-hosting analysis
│   └── ...                           # report, calculation spreadsheet, raw tool-timing log, timing script
├── Q2_26K-7601/                      # Q2: LoRA / QLoRA / DoRA / AdaLoRA fine-tuning
│   ├── README.md
│   ├── Assignment_Final_Question_no_2_26K-7601.ipynb
│   ├── Report_Question_2_26K-7601.docx
│   ├── Report_Question_2_26K-7601.pdf
│   └── q2_outputs/
│       ├── results.json              # every metric of every run
│       └── figures/
│           ├── loss_curves_from_results.png
│           └── rank_sweep_from_results.png
├── Q3_26K-7601.ipynb                 # Q3: knowledge distillation
├── Q4_26K-7601.ipynb                 # Q4: LLM evaluation metrics
└── Q3_Q4_26K-7601_Numerical.pdf      # hand-worked solutions for Q3 and Q4
```

## Notes

- Prices and model specifications were collected from provider pages on the dates given in the report.
- Tool timings were measured on my own machine.
- AI tools were used as stated in the declaration in each report.

## Acknowledgments

- **AI assistance:** an AI assistant (Claude, Opus 5.5) was used to review and improve the code and documentation.
