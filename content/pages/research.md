---
title: Research
heading: Research Areas
---
See the [publications page](/publications/) for our papers, and the [team page](/team/) for the people behind them.

<div class="areas">
<a href="#agents"><span class="icon icon-agents"></span><strong>Agents</strong><span>How do agents work together, and act in the physical world?</span></a>
<a href="#reasoning"><span class="icon icon-reasoning"></span><strong>Reasoning</strong><span>How can models reason in ways we can trust?</span></a>
<a href="#safety"><span class="icon icon-safety"></span><strong>Safety and Alignment</strong><span>How do we keep AI safe, and true to what people intend?</span></a>
<a href="#languages"><span class="icon icon-languages"></span><strong>Languages and Modalities</strong><span>How do we make AI work for everyone, beyond English text?</span></a>
<a href="#lifelong"><span class="icon icon-lifelong"></span><strong>Efficient and Lifelong Learning</strong><span>How can models do more with less, and keep improving?</span></a>
<a href="../prospective/"><span class="icon icon-join"></span><strong>Join us</strong><span>I'm looking for motivated PhD students. Read this first, then get in touch.</span></a>
</div>

### <span class="icon icon-agents"></span> Agents {#agents .area}

*How do agents work together, and act in the physical world?*
{: .question}

<div class="tags" markdown="1">

- Multi-agent systems
- Embodied (physical) AI
- Active agents
- World models
- Social simulation
- Code generation

</div>

We study how agents should be organised to collaborate, and how embodied agents close the loop between perception, reasoning and action. We are exploring world models that let agents anticipate the consequences of their actions. We are also interested in active agents that eagerly interact with their environment to learn.

<div class="callout" markdown="1">
**What if translating a novel were teamwork?** [TransAgents](https://aclanthology.org/2025.tacl-1.42/) runs a virtual translation company, from CEO to proofreader. Human evaluators preferred its translations to the traditional human references.
</div>

<div class="papers" markdown="1">

Selected papers

- [CARD](https://proceedings.iclr.cc/paper_files/paper/2026/hash/fdc05db30de212a4137efd86208b6bf6-Abstract-Conference.html) <span class="note">ICLR 26</span>
- [Distributional World Models](https://arxiv.org/abs/2610.30657) <span class="note">arXiv 26</span>
- [JRDB-AVR](https://neurips.cc/virtual/2026/poster/139326) <span class="note">NeurIPS 26</span>
- [Mini-BEHAVIOR-Gran](https://aclanthology.org/2026.emnlp-main.69/) <span class="note">EMNLP 26</span>
- [TransAgents](https://aclanthology.org/2025.tacl-1.42/) <span class="note">TACL 25</span>

</div>

### <span class="icon icon-reasoning"></span> Reasoning {#reasoning .area}

*How can models reason in ways we can trust?*
{: .question}

<div class="tags" markdown="1">

- Latent reasoning
- Inference-time scaling
- Reinforcement learning
- Knowledge graphs
- Causality
- AI for science
- Neuro-symbolic methods

</div>

We take a neuro-symbolic approach, combining LLMs with structured knowledge such as knowledge graphs, so their reasoning is more faithful and checkable. We also study how models can reason in latent space and not only in words, and how to improve their reasoning through reinforcement learning and inference-time scaling. Another focus is causality: how well LLMs can discover causal relations and reason about them, including for scientific questions.

<div class="callout" markdown="1">
**Can an LLM stick to the facts?** [Graph-constrained Reasoning](https://proceedings.mlr.press/v267/luo25t.html) builds a knowledge graph into how the model generates text, and reports zero reasoning hallucination.
</div>

<div class="papers" markdown="1">

Selected papers

- [GTS](https://aclanthology.org/2026.emnlp-main.341/) <span class="note">EMNLP 26</span>
- [Latent-R1](https://arxiv.org/abs/2612.31836) <span class="note">arXiv 26</span>
- [G-reasoner](https://proceedings.iclr.cc/paper_files/paper/2026/hash/67e2da8af2476c7441c881fc253042a6-Abstract-Conference.html) <span class="note">ICLR 26</span>
- [Graph-constrained Reasoning](https://proceedings.mlr.press/v267/luo25t.html) <span class="note">ICML 25</span>
- [IRIS](https://aclanthology.org/2025.acl-long.463/) <span class="note">ACL 25</span>
- [AIPO](https://arxiv.org/abs/2605.08401) <span class="note">arXiv 26</span>

</div>

### <span class="icon icon-safety"></span> Safety and Alignment {#safety .area}

*How do we keep AI safe, and true to what people intend?*
{: .question}

<div class="tags" markdown="1">

- Multimodal safety
- LLM safety
- Privacy
- Human intentions and preferences
- Personalisation
- Culture, norms and values

</div>

We find and fix failures in text, speech and multimodal/action models, and align models with people's intentions, values and cultures. This includes making audio-text models safer without refusing harmless requests, protecting privacy, and removing unwanted knowledge from models. We are also interested in safety in the physical world.

On alignment, we personalise models when a user's objectives compete, and study socio-cultural alignment: whether agents respect cultural norms while completing tasks, and how models can represent differing views across populations.

<div class="callout" markdown="1">
**Are models still safe when you talk to them?** Often not. In [our red teaming](https://aclanthology.org/2025.naacl-long.470/), harmful questions asked in audio got past open-source audio models 69% of the time on average.
</div>

<div class="papers" markdown="1">

Selected papers

- [DIET](https://doi.org/10.1609/aaai.v40i27.39431) <span class="note">AAAI 26</span>
- [Conformal Privacy Auditing](https://aclanthology.org/2026.emnlp-main.58/) <span class="note">EMNLP 26</span>
- [CONGRAD](https://aclanthology.org/2026.eacl-long.299/) <span class="note">EACL 26</span>
- [Audio Is the Achilles' Heel](https://aclanthology.org/2025.naacl-long.470/) <span class="note">NAACL 25</span>
- [Balancing Safety and Over-Rejection](https://aclanthology.org/2025.emnlp-main.510/) <span class="note">EMNLP 25</span>
- [MATO](https://neurips.cc/virtual/2026/poster/150723) <span class="note">NeurIPS 26</span>

</div>

<div class="papers" markdown="1">

On socio-cultural alignment

- [LiveCultureBench](https://aclanthology.org/2026.acl-long.1247/) <span class="note">ACL 26</span>
- [Distributional Alignment under Domain Shift](https://aclanthology.org/2026.findings-acl.1026/) <span class="note">ACL 26 Findings</span>
- [CultureInstruct](https://aclanthology.org/2025.naacl-long.465/) <span class="note">NAACL 25</span>

</div>

### <span class="icon icon-languages"></span> Languages and Modalities {#languages .area}

*How do we make AI work for everyone, beyond English text?*
{: .question}

<div class="tags" markdown="1">

- Machine translation
- Low-resource languages
- Language documentation
- Speech and audio
- Paralinguistics
- Vision
- Visual reasoning

</div>

We work on machine translation, from simultaneous speech translation to long literary texts, and extend models to more languages and dialects, and to speech, images and video. In speech, we also leverage paralinguistic information: not only what is said, but how it is said. We work with communities and annotators on language documentation, and on developing resources for under-resourced languages, e.g. the Silk Road languages.

<div class="callout" markdown="1">
**Does learning a new language hurt the old one?** Not in our study. [Teaching Llama Persian](https://aclanthology.org/2025.coling-main.594/) can improve its accuracy on Persian classification tasks, with no harm to its English and sometimes gains.
</div>

<div class="papers" markdown="1">

Selected papers

- [CoV](https://aclanthology.org/2026.findings-acl.1623/) <span class="note">ACL 26 Findings</span>
- [Persian Llama](https://aclanthology.org/2025.coling-main.594/) <span class="note">COLING 25</span>
- [Conversational SimulMT](https://aclanthology.org/2025.iwslt-1.8/) <span class="note">IWSLT 25</span>
- [NLP for Dialects](https://doi.org/10.1145/3712060) <span class="note">ACM CSUR 25</span>
- [Paralinguistic Awareness](https://arxiv.org/abs/2603.11947) <span class="note">arXiv 26</span>

</div>

### <span class="icon icon-lifelong"></span> Efficient and Lifelong Learning {#lifelong .area}

*How can models do more with less, and keep improving?*
{: .question}

<div class="tags" markdown="1">

- Efficient inference
- Data selection
- Continual learning
- Memory
- Self-improvement

</div>

We design faster inference algorithms and serving systems, compress the memory models use during inference, and select the training data that matters most.

We also study how models and agents keep learning over their lifetime: taking in new experiences, merging them with what they already know, and recalling them accurately much later. Memory is central to this: what to store, how to consolidate it, and when it turns into new capabilities. The longer-term goal is agents that improve themselves over time.

<div class="callout" markdown="1">
**How much training data is enough?** Sometimes very little. By picking the examples with the most consistent style, [SCAR](https://aclanthology.org/2025.acl-long.625/) can match or beat training on the full dataset with as little as 0.7% of it.
</div>

<div class="papers" markdown="1">

Selected papers

- [MiniCache](https://papers.nips.cc/paper_files/paper/2024/hash/fd0705710bf01b88a60a3d479ea341d9-Abstract-Conference.html) <span class="note">NeurIPS 24</span>
- [SCAR](https://aclanthology.org/2025.acl-long.625/) <span class="note">ACL 25</span>
- [MoE LLM Serving](https://arxiv.org/abs/2606.15177) <span class="note">arXiv 26</span>

</div>

<div class="papers" markdown="1">

On memory and lifelong learning

- [LifeSpan Cognitive Systems](https://openreview.net/forum?id=LZ9FmeFeLV) <span class="note">TMLR 25</span>
- When Does Memory Become Capability? <span class="note">ICLR 27</span>
- [Continual Learning of LLMs](https://aclanthology.org/2025.emnlp-tutorials.7/) <span class="note">EMNLP 25 Tutorial</span>
- [From Continual Learning to Self-Evolving Agents](https://wutong8023.site/acml2026-self-evolving-agents/) <span class="note">ACML 26 Tutorial</span>

</div>
