# Working state of this page (NVIDIA silicon roadmap)

This file is the update log for the automated nightly maintenance of this site. It is not linked from the page and,
because it sits in a folder that starts with an underscore, GitHub Pages (Jekyll) does not publish it.

- Last nightly check: 2026-12-15
- Last change to the page: 2026-12-15
- Sections checked in the last run: generation profiles: Meldungen

## What this page covers

One German page: timeline, comparison table (8 generations x 22 features), one profile per generation (Ampere ... Feynman) and a technology atlas. Source `nvidia-roadmap.html`, `build.sh` makes `index.html`. The nightly job adds dated official Nvidia news to the 'Meldungen' block of the matching generation profile (marked announced or released, linked to the primary source). Table and profile values are NOT changed automatically: a contradicting or new value is listed below as 'value change proposed' for a human to check.

## Sources used (newest last, with date)

- 2026-11-16 [NVIDIA Vera Rubin NVL72 Achieves up to 2x Blackwell Ultra Performance in MLPerf Training v6.1](https://developer.nvidia.com/blog/nvidia-vera-rubin-nvl72-achieves-up-to-2x-blackwell-ultra-performance-in-mlperf-training-v6-1/) (Nvidia Technical Blog)
- 2026-12-08 [Scale Coding Agents with Amazon Ergo on NVIDIA Vera Rubin and NVIDIA Blackwell](https://developer.nvidia.com/blog/scale-coding-agents-with-amazon-ergo-on-nvidia-vera-rubin-and-nvidia-blackwell/) (Nvidia Technical Blog)
- 2026-12-14 [NVIDIA TensorRT LLM Delivers Fastest MLPerf v6.1 RL Training on NVIDIA Vera Rubin](https://developer.nvidia.com/blog/nvidia-tensorrt-llm-delivers-fastest-mlperf-v6-1-rl-training-on-nvidia-vera-rubin/) (Nvidia Technical Blog)
- 2026-10-22 [Running Frontier-Class AI Models Across 8 NVIDIA DGX Spark Nodes](https://developer.nvidia.com/blog/running-frontier-class-ai-models-across-8-nvidia-dgx-spark-nodes/) (Nvidia Technical Blog)

## Open items: candidate news not yet added

- none

## Update procedure

1. Pull the repository (git pull --rebase).
2. Collect news since the last run from the primary-source feeds below (company newsrooms, research blogs, journals).
3. Triage: keep only items that are (board) a concrete AI use case with a named organisation and a measurable
   outcome, or (Nvidia page) Nvidia product, model, partnership or financial news. Fetch each primary page; it must
   answer HTTP 200.
4. Extract the key facts from the primary page; mark each item announced / early access / released / pilot / production.
5. Check against the current page text; skip what the page already says.
6. Draft one short dated sentence in the page's own style and language(s), with the source link. Every number must
   appear in the source. Nvidia page: observed facts only, no what-if.
7. Apply at most 3 edits per night; everything else goes to the candidate list below.
8. Gates: every new link answers HTTP 200; the page loads headless with 0 console errors; no internal or personal
   data in the diff; author mendeltem without co-author lines. Then one commit, pull --rebase, push.
   Any failed gate: no push. Undo a published update with `git revert <commit>`.
9. Date rule (user, 01.12.2026): whenever something is updated, also update every date on the page that refers to
   it -- "Stand"/"as of"/last-updated stamps, per-section and per-company dates, "Quartal bis" rows. Never touch a
   date whose content was not re-checked. In this job: a news line carries its own date; a card update moves the
   board's "As of" date; quarter and price refreshes (repo tools quartale.py, kurse.py) set their own stamps; a
   company's assessment date ("Einordnung", analysen.json "stand") changes only when its whole text was re-checked.

## Primary-source feeds

- NVIDIA Newsroom: https://nvidianews.nvidia.com/releases.xml
- NVIDIA Blog: https://blogs.nvidia.com/feed/
- NVIDIA Technical Blog: https://developer.nvidia.com/blog/feed

<!-- state-json
{
 "last_run": "2026-12-15",
 "last_update": "2026-12-15",
 "sections_checked": [
  "generation profiles: Meldungen"
 ],
 "sources": [
  {
   "date": "2026-11-16",
   "title": "NVIDIA Vera Rubin NVL72 Achieves up to 2x Blackwell Ultra Performance in MLPerf Training v6.1",
   "url": "https://developer.nvidia.com/blog/nvidia-vera-rubin-nvl72-achieves-up-to-2x-blackwell-ultra-performance-in-mlperf-training-v6-1/",
   "feed": "Nvidia Technical Blog"
  },
  {
   "date": "2026-12-08",
   "title": "Scale Coding Agents with Amazon Ergo on NVIDIA Vera Rubin and NVIDIA Blackwell",
   "url": "https://developer.nvidia.com/blog/scale-coding-agents-with-amazon-ergo-on-nvidia-vera-rubin-and-nvidia-blackwell/",
   "feed": "Nvidia Technical Blog"
  },
  {
   "date": "2026-12-14",
   "title": "NVIDIA TensorRT LLM Delivers Fastest MLPerf v6.1 RL Training on NVIDIA Vera Rubin",
   "url": "https://developer.nvidia.com/blog/nvidia-tensorrt-llm-delivers-fastest-mlperf-v6-1-rl-training-on-nvidia-vera-rubin/",
   "feed": "Nvidia Technical Blog"
  },
  {
   "date": "2026-10-22",
   "title": "Running Frontier-Class AI Models Across 8 NVIDIA DGX Spark Nodes",
   "url": "https://developer.nvidia.com/blog/running-frontier-class-ai-models-across-8-nvidia-dgx-spark-nodes/",
   "feed": "Nvidia Technical Blog"
  }
 ],
 "candidates": [],
 "meldungen": {
  "rubin": [
   {
    "datum": "2026-11-16",
    "text": "Nvidia gibt bekannt, dass das Vera Rubin NVL72 in MLPerf Training v6.1 bis zu 2x mehr Leistung als GB300 NVL72 erreicht und alle sieben Benchmarks gewinnt. Das System ist verfuegbar.",
    "url": "https://developer.nvidia.com/blog/nvidia-vera-rubin-nvl72-achieves-up-to-2x-blackwell-ultra-performance-in-mlperf-training-v6-1/",
    "quelle": "Nvidia Technical Blog",
    "text_en": "NVIDIA reports that Vera Rubin NVL72 reaches up to 2x the performance of GB300 NVL72 in MLPerf Training v6.1 and wins all seven benchmarks. The system is available."
   },
   {
    "datum": "2026-12-08",
    "text": "Nvidia kuendigt an, Amazon Ergo auf Vera Rubin und Blackwell zu optimieren: bis zu 89.500 Tokens pro Sekunde pro GPU und 6,5 Millionen Tokens pro Sekunde im Vera Rubin NVL72. Amazon Ergo ist unter der Open-Weights-Lizenz auf Hugging Face verfuegbar.",
    "url": "https://developer.nvidia.com/blog/scale-coding-agents-with-amazon-ergo-on-nvidia-vera-rubin-and-nvidia-blackwell/",
    "quelle": "Nvidia Technical Blog",
    "text_en": "NVIDIA announces it is optimising Amazon Ergo for Vera Rubin and Blackwell: up to 89,500 tokens per second per GPU and 6.5 million tokens per second in Vera Rubin NVL72. Amazon Ergo is available on Hugging Face under an open-weights licence."
   },
   {
    "datum": "2026-12-14",
    "text": "Nvidia gibt bekannt, dass TensorRT LLM als Rollout-Engine auf Nvidia Vera Rubin im MLPerf-Training-v6.1-GRPO-Benchmark die schnellsten Trainingszeiten erreicht: 28,47 Minuten bei 56 GPUs und 24,82 Minuten bei 64 GPUs.",
    "text_en": "Nvidia announced that TensorRT LLM as rollout engine on Nvidia Vera Rubin achieved the fastest training times in the MLPerf Training v6.1 GRPO benchmark: 28.47 minutes at 56 GPUs and 24.82 minutes at 64 GPUs.",
    "url": "https://developer.nvidia.com/blog/nvidia-tensorrt-llm-delivers-fastest-mlperf-v6-1-rl-training-on-nvidia-vera-rubin/",
    "quelle": "Nvidia Technical Blog"
   }
  ],
  "blackwell": [
   {
    "datum": "2026-10-22",
    "text": "Nvidia kuendigt offiziellen Support fuer Acht-Knoten-Cluster des DGX Spark an, der den vereinheitlichten Speicher auf 1 TB skaliert. Der Support in Nvidia Sync soll bis Ende des Jahres verfuegbar werden.",
    "text_en": "Nvidia announced official support for eight-node DGX Spark clusters, scaling unified memory to 1 TB. Support in Nvidia Sync is coming by the end of the year.",
    "url": "https://developer.nvidia.com/blog/running-frontier-class-ai-models-across-8-nvidia-dgx-spark-nodes/",
    "quelle": "Nvidia Technical Blog"
   }
  ]
 }
}
-->
