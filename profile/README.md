<p align="center">
  <a href="https://corollary-labs.com/?utm_source=github&utm_medium=org-profile&utm_content=banner">
    <img src="https://raw.githubusercontent.com/Corollary-Labs-bio/.github/main/profile/img/banner.png" alt="Corollary Labs: the AI research agent for scientific discovery. Ask a question. It runs the science." width="100%">
  </a>
</p>

**Corollary is an AI research agent for scientific discovery.** Ask a question in plain language and it runs the models, the analysis and the database queries for you, then returns an answer with its sources. It works in the browser, on machines of its own: no GPU, nothing to install.

<p align="center">
  <a href="https://corollary-labs.com/agent?utm_source=github&utm_medium=org-profile&utm_content=cta-agent"><b>Ask the research agent</b></a> &nbsp;·&nbsp;
  <a href="https://corollary-labs.com/catalog?utm_source=github&utm_medium=org-profile&utm_content=cta-catalog"><b>Browse the catalogue</b></a> &nbsp;·&nbsp;
  <a href="https://corollary-labs.com/run?utm_source=github&utm_medium=org-profile&utm_content=cta-compare"><b>Compare models by task</b></a> &nbsp;·&nbsp;
  <a href="https://corollary-labs.com/developers?utm_source=github&utm_medium=org-profile&utm_content=cta-api"><b>Developer API</b></a>
</p>

<!-- stats:start -->
| | |
|---|---|
| **215** of 404 open scientific AI models | run online: structure prediction, protein design, docking, genomics, chemistry, imaging |
| **106** scientific databases | queried live by the agent, with no API key of your own |
| **49** bioinformatics programs · **143** nf-core pipelines | installed and run for you |
| **255** datasets | browse rows, schema and statistics in the browser |
<!-- stats:end -->

## What is here

| Repository | What it is |
|---|---|
| [**awesome-ai-for-science**](https://github.com/Corollary-Labs-bio/awesome-ai-for-science) | Every open scientific AI model in the catalogue, by task: what it does, what its licence allows, and whether it runs online. Also as CSV and JSON. Rebuilt weekly. |
| [**corollary-python**](https://github.com/Corollary-Labs-bio/corollary-python) | A small Python client and `corollary` command line: run a model or ask the agent from code. No dependencies. |
| [**corollary-mcp**](https://github.com/Corollary-Labs-bio/corollary-mcp) | Connect Claude, ChatGPT, Cursor or VS Code to the catalogue over MCP. No key. Includes a skill for coding agents. |
| [**badges**](https://github.com/Corollary-Labs-bio/badges) | "Run on Corollary" badges for a model's README, with a ready-made line for every model that runs. |

## Try it in a minute

Ask your AI assistant which model fits a task. No account:

```bash
claude mcp add --transport http corollary https://corollary-labs.com/mcp
```

Fold a protein from a terminal, with an [API key](https://corollary-labs.com/developers/keys):

```bash
pip install git+https://github.com/Corollary-Labs-bio/corollary-python
corollary run esmfold2 sequence=MKTAYIAKQRQISFVKSHFSRQLEERLGLIEVQ -o fold/
```

Or hand the agent the whole question:

```bash
corollary ask "Dock aspirin into COX-2 (PDB 5F19) and summarise the best pose" -o results/
```

## Elsewhere

[Website](https://corollary-labs.com) · [Science AI Radar](https://corollary-labs.com/radar), daily notes on new AI releases for science · [Hugging Face](https://huggingface.co/Corollary-Labs), with free trial Spaces for many of the models · [YouTube](https://www.youtube.com/@CorollaryLabs) · [LinkedIn](https://www.linkedin.com/company/corollary-labs/)

<sub>Corollary is a non-commercial research demonstrator, free to use and provided without warranty, operated by Kernel Science SRL. It is not for clinical, diagnostic or safety-critical decisions. Each model keeps its own licence, shown on its page.</sub>
