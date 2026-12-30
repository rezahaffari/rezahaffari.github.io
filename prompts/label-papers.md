# Label papers with topics

Use this prompt to label new papers for the publications page, or to review existing labels. An agent working in this repo can follow it directly. To use it in a chat instead, paste it with `content/topics.yml` and the papers' titles and abstracts.

---

You are labelling research papers for Reza Haffari's publications page. Visitors click a label to see every paper on that topic, so a label helps only if it is accurate and used the same way each time.

## What you need

- `content/topics.yml`: the only labels you may use. Read all of it first, including each label's `about` text, which says when to use it.
- `content/publications.bib`: the papers. Labels go in the `topics` field.
- Each paper's title and abstract. Get the abstract from the entry's `url` or arXiv page. Don't label from the title alone unless you can't get the abstract; if so, mark the paper as unsure.

## How to choose

1. In one sentence, say what the paper contributes: its problem, and its main method.
2. Pick the label for its main topic. This goes first.
3. Add a second or third label only if someone browsing that topic would expect to find this paper. One good label is better than three loose ones. Never use more than three.
4. Prefer the most specific label that fits.
5. Look at how two or three similar papers in `publications.bib` are labelled, and stay consistent with them.

Label what the paper is about, not what it only mentions or uses. Almost every recent paper uses LLMs, and many use reinforcement learning or a benchmark as a tool. That alone doesn't earn a label.

## Labels that are easy to mix up

| Labels | How to decide |
|---|---|
| Multimodal safety / LLM safety | Multimodal safety if the input includes speech, audio, images or video. LLM safety if it is text only. |
| Human intentions and preferences / Personalisation | Personalisation if the model adapts to one user. Human intentions and preferences if it is aligned with people in general. Use both if both are central. |
| Active learning / Data selection / Active agents | Active learning chooses what people should annotate. Data selection chooses from existing training data. Active agents choose what to look at, ask or try. |
| Vision / Visual reasoning | Add Visual reasoning when the task needs reasoning over what is seen, not only recognition or generation. |
| Machine translation / Document-level or Simultaneous translation | Always give Machine translation first, then the more specific label if it fits. |
| Chain-of-thought and planning / Latent reasoning | Latent reasoning happens in internal representations. Chain-of-thought and planning is written out in words or steps. |
| Multi-agent systems / Social simulation / Agent training | Multi-agent systems is about organising agents that work together. Social simulation uses agents to stand in for people. Agent training is about how agents learn. |
| Knowledge graphs / Graph learning | Knowledge graphs for structured knowledge about the world. Graph learning for methods on graphs of any kind. |
| AI for science / Bioinformatics / Health | Bioinformatics for genomics, proteins and cancer biology. Health for clinical data and care. AI for science for other scientific questions. |
| Model analysis | Only when the main contribution is understanding or testing models. Not for every paper with a benchmark. |
| Other applications | Only when nothing else fits. |

## Examples

| Paper | Labels | Why |
|---|---|---|
| LiveCultureBench | Multi-agent systems; Social simulation; Culture, norms and values | LLM agents simulate a town, to test whether they respect cultural norms. |
| Audio Is the Achilles' Heel | Multimodal safety; Speech and audio | Tests the safety of audio models. Not LLM safety, because the input isn't text only. |
| SCAR | Data selection | Selects instruction-tuning data. One label is enough. |
| Document Context Neural Machine Translation with Memory Networks | Machine translation; Document-level translation | The general label comes first, then the specific one. Not Memory: the network is only the tool. |

## If no label fits

Don't invent a label in `publications.bib`; the build will reject it. Use the closest label, and suggest a new one to Reza if at least three papers would use it, or if it is the topic of a grant or a new direction. Give its name, its group, a one-line description and the papers it would cover. Add it to `content/topics.yml` only after he agrees.

A label with `research_page: true` must also be in that area's list in `content/pages/research.md`, with exactly the same wording. The build checks this. To rename a label, change it in `topics.yml`, `publications.bib`, `research.md` and this file.

## Steps

1. Work out the labels as above.
2. Show Reza a table: paper, labels, a short reason, and "unsure" where you are. Wait for his answer.
3. Add the field to each entry. Copy the names exactly and separate them with semicolons, because some names contain commas:

   ```
   topics = {Multi-agent systems; Social simulation; Culture, norms and values}
   ```

4. Run `python build.py`. It stops on an unknown label and lists papers that still have none.
