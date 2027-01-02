# Teacher Agent Skills — From download to your first lesson

No coding is required for the ordinary ChatGPT workflow. The pack is free and open source; the AI app you use may have separate access or usage requirements.

> v1.4.3 quick-start. Teacher review remains essential; actual classroom and native-agent trials are pending.

## 1. Download and extract

Open **[the latest Teacher Agent Skills release](https://github.com/Atakors/teacher-agent-skills/releases/latest)** and download the named ZIP under Assets. The single-file starters are introduced in v1.2.2; older releases use the multi-file route below. Then extract the ZIP (Windows: right-click → Extract All; Mac: double-click). Keep **skills/** and **curriculum/** together: the skills contain the teaching workflows and curriculum provides the grade, term, sequence and section rules.

For later versions, check the [latest release](https://github.com/Atakors/teacher-agent-skills/releases/latest) and download the named ZIP under **Assets**. GitHub's **Code → Download ZIP** is an alternative source snapshot, not the tested release asset.

## 2. Easiest route: ordinary ChatGPT

This is a manual context workflow, not native skill installation. For flashcards select 1–9 cards per A4 page first; full pages follow your choice, and the final page contains only remaining words. For illustrated flashcards enable or choose an image-generation-capable ChatGPT session; request the actual image tool, then A4 PDF layout. If unavailable, the skill returns image prompts or a clearly labelled word-only draft, not SVG artwork.

1. Open the extracted `starters/` folder. Choose one file: [3PS.txt](starters/3PS.txt), [4PS.txt](starters/4PS.txt), or [5PS.txt](starters/5PS.txt). Each file contains the curriculum for that grade, the shared gate, exact section page/phonics/literacy index, twelve skill instructions and the plain editable lesson template.
2. Start a new ChatGPT chat. Attach **that one TXT file** using + / Add photos & files. If upload is unavailable or your quota is reached, paste the text instead. For long pasted context, send labelled parts in the same chat and ask it to wait until you finish; app access and limits vary.
3. Ask a specific request. For the 4PS starter, for example:

> Use the attached 4PS starter and its lesson-plan-dz instructions. Identify the term, sequence and section first. Create a 60-minute 4PS School Mapping lesson using the board and notebooks only. The confirmed target chunks are next to and opposite; phonics is voiced /ð/. Include differentiation, exactly three exit checks and their answer key. English only. Verify every map relationship; do not add untaught location language.

The original multi-file route still works where your upload quota allows: attach the relevant `skills/<skill>/SKILL.md`, `curriculum/GATE.md`, `curriculum/section-targets.yaml`, `curriculum/README.md`, `curriculum/curriculum.yaml` and your grade file. Paste any file you cannot attach. A one-file starter is easier on a limited plan. Reattach the starter in a new chat or add it to a ChatGPT Project where available. This is manual context, not a native skill installation; always check outcomes against the real guide and your allotment.

## 3. Optional: native desktop-agent installation

Install and sign in to your chosen agent first, then copy the twelve folders **inside** the extracted skills folder into its skills directory. Copy the files **inside** curriculum into the matching curriculum directory. Hidden folders start with a dot; show hidden files if needed.

| Agent | Skills folder | Curriculum folder | Invoke |
|---|---|---|---|
| Claude Code | `~/.claude/skills/` | `~/.claude/curriculum/` | `/lesson-plan-dz` |
| Cursor (inside your project) | `.cursor/skills/` | `.cursor/curriculum/` | Agent slash menu |
| Codex (inside your project) | `.agents/skills/` | `.agents/curriculum/` | `$lesson-plan-dz` or CLI `/skills` |

For Windows, your home folder is usually `C:\Users\YourName`; on macOS/Linux, `~` means your home folder. For Cursor or Codex, create a dedicated project folder such as TeacherWork and open that folder in the app.

Your structure must look like this (example shown for Claude Code):

```
.claude/
  skills/
    lesson-plan-dz/
      SKILL.md
    exit-ticket/
      SKILL.md
    ...ten more skill folders...
  curriculum/
    README.md
    GATE.md
    section-targets.yaml
    curriculum.yaml
    3ps.md
    4ps.md
    5ps.md
```

Never nest `curriculum/curriculum/` or `skills/skills/`. Restart or reopen the agent if the skill list does not refresh. Use the native invocation and ask just like a teacher.

## 4. Twelve ready-to-use prompts

| Skill | Try this |
|---|---|
| lesson-plan-dz | 4PS School Mapping, 60 min, board only |
| exit-ticket | 3PS Family, exactly 3 questions and answer key |
| worksheet-maker | 3PS Home, one 15-minute A4 worksheet with support/core/challenge |
| pronunciation-drill | 4PS School Mapping, voiced /ð/, a 3-minute drill |
| correction-codes | Mark this anonymised pupil sentence with correction codes |
| classroom-management | My class won't settle after break; give me a quiet attention routine |
| teacher-content | Write a natural Algerian Darija post about wait time |
| exam-maker | Create a labelled practice assessment using the verified grade and format |
| remediation-planner | Use anonymous 3PS School Objects evidence to propose a five-minute re-teach |
| flashcards-maker | Four AI-illustrated picture-word cards for taught 3PS School Objects |
| listening-designer | Three teacher-read School Objects listening items with separate key |
| speaking-missions | A/B hidden-object partner cards with two asks and two answers each |

For a whole package, use the [Plan → Teach → Assess → Remediate workflow](WORKFLOW.md).

## 5. Before printing or sharing

- Confirm the right grade, term, sequence and section.
- Check grammar, vocabulary and sounds against the Didactic Guide and taught content.
- No past tense or can/can't in 3PS/4PS pupil tasks; 5PS can only for taught requests.
- Keep lesson plans, classroom worksheets and exit tickets English-only.
- Check that the answer key matches, timings add up and responses are not pre-marked.
- AI makes mistakes. Teachers retain final approval. Remove identifying pupil details before sharing pupil work with any AI service.

## 6. Update

For public users, download the named ZIP from the [latest release](https://github.com/Atakors/teacher-agent-skills/releases/latest) when a version changes. Back up your customisations, replace only the skill folders and their curriculum files included in that release, keep your other skills/configuration, and verify that no folder was nested. Reopen the app.

Platform references: [Claude Code skills](https://code.claude.com/docs/en/skills) · [Cursor skills](https://cursor.com/docs/context/skills) · [Codex skills](https://developers.openai.com/codex/skills). Platform features and account requirements can change.

## Teacher pilot review

For reviewers of this twelve-skill release, start with [pilot/README.md](pilot/README.md). Open `pilot/pilot-dashboard.html` locally, choose cases, and independently record first-pass and retest findings. The latest release contains twelve skills; earlier release archives remain available.
