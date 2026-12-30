# Do people bring counseling topics to AI for work or for themselves?

**Mostly for themselves.** In October 2026, 86% of Claude conversations on community and social service topics were personal and 11% were for work. Across all topics, 47% were for work.

**What I recommend:** before a nonprofit says "our field already uses AI," it should ask its own team. Data on topics cannot answer that.

![Share of Claude conversations that were personal, coursework or work, by topic, October 2026](charts/use_by_topic.png)

## Results

| Claude conversations, October 2026, worldwide | Personal | Coursework | Work |
|---|---|---|---|
| Community and social service topics | 85.7% | 3.2% | 11.2% |
| Mental health counselor tasks only | 82.9% | 3.4% | 13.7% |
| All topics | 36.9% | 15.9% | 47.3% |

The pattern held in the three months I checked. For community and social service topics, work was 9.8% in August, 10.4% in September and 11.2% in October.

## The easy mistake
This group also ranks first of 22 in "augmentation" (the person and the AI working through something together): 65.2%. Read quickly, that sounds like "counselors use AI as a helper."

It does not say that. The occupation is assigned from the topic of the conversation, not from the job of the person typing. Only about 1 in 9 of these conversations is for work.

## Data
[Anthropic Economic Index](https://huggingface.co/datasets/Anthropic/EconomicIndex) (release-2026-10, v1.0), Anthropic, 2026, [CC-BY](https://creativecommons.org/licenses/by/4.0/). The file is 1.9 GB and is not included here; [data/README.md](data/README.md) says where to download it.

## What this does not show
- It is one AI product, not all of them.
- A model classified the topic and the use of each conversation.
- It does not show who was typing, whether the answer helped, or whether it was safe.
- The number of conversations in each group is not published, so there are no confidence intervals.
- These topics are 1.5% of all conversations, and the sampling method changed in October 2026.

## Why I looked at this
People tell me all the time that they talk to ChatGPT or another AI. I think they don't want to be judged, by a counselor or by their own family. AI validates you. It reminds me of *The Social Dilemma*: you get exactly what you're searching for. But validation isn't the same as being right, and AI has given me wrong information too. I tell people it isn't reliable for personal advice, because it isn't a human giving it.

This is my experience and opinion, not a result of the data.

## What other studies found
- 11 AI models sided with users about 49% more often than people did ([Cheng, 2026](https://news.stanford.edu/stories/2026/03/ai-advice-sycophantic-models-research)).
- 86% of AI answers about tech-enabled abuse fell short on accuracy, completeness or safety ([Prakash, 2026](https://engineering.nyu.edu/news/ai-chatbots-often-give-unsafe-or-incomplete-advice-survivors-tech-enabled-abuse-study-finds)).
- But 73% of 270 people who used ChatGPT for emotional support called it helpful or very helpful ([Luo, 2025](https://doi.org/10.2196/77951)).

## Skills in this project
- **Python:** reading a 1.9 GB file line by line, chart
- **Critical reading:** checking what a category really measures
- **Communication:** a plain answer, its limits and a recommendation

## Run it
    pip install -r requirements.txt
    python python/run.py data/claude_ai.csv

| Folder | What is inside |
|---|---|
| `python/` | Reads the file, keeps the figures used here and draws the chart |
| `data/` | The published percentages used here, with no conversations |

## How to cite this
Cortorreal, J. (2026). *People bring counseling topics to AI for themselves, rarely for work* (Version 1.0.0) [Independent data analysis]. Zenodo. https://doi.org/10.5281/zenodo.25811892

By Johany Cortorreal. I used AI (Claude) as a tool for the code, analysis and drafting. I reviewed the results and I am responsible for them. Claude is made by Anthropic, the source of this data.
