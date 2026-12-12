<!--
Template for millen-* repositories. Replace NAME, delete sections that do not apply,
and keep the order. Translations, if any, go in README.zh.md and README.ja.md with the
same headings. Delete this comment.
-->

<p align="center"><img src="docs/cover.en.png" alt="millen-NAME: one sentence on what it does" width="880"></p>

<p align="center"><b>English</b> · <a href="README.zh.md">中文</a> · <a href="README.ja.md">日本語</a></p>

<p align="center">
<a href="https://github.com/millennialdreamer/millen-NAME/actions/workflows/ci.yml"><img src="https://github.com/millennialdreamer/millen-NAME/actions/workflows/ci.yml/badge.svg" alt="ci"></a>
<a href="LICENSE"><img src="https://img.shields.io/badge/license-Apache--2.0-24292f" alt="Apache-2.0"></a>
<a href="SKILL.md"><img src="https://img.shields.io/badge/agent%20skill-SKILL.md-d1462f" alt="Agent skill"></a>
</p>

# millen-NAME

**One sentence: what you give it, what you get back.**

Two or three short paragraphs: who it is for, what it does, and what it does not do. If the
method works by hand, say so; the scripts are optional checks.

## What it answers

| Your question | What you get |
|---|---|
| … | … |

## Install

**Claude Code**, as a plugin:

```text
/plugin marketplace add millennialdreamer/millen-NAME
/plugin install millen-NAME@millen-NAME
```

**Any agent the Skills CLI supports** (Claude Code, Codex, Cursor, Gemini CLI and others):

```bash
npx skills add millennialdreamer/millen-NAME
```

**By hand**: clone the repository into the folder your agent loads skills from (`~/.claude/skills/` for Claude Code, `~/.agents/skills/` for Codex):

```bash
git clone https://github.com/millennialdreamer/millen-NAME ~/.claude/skills/millen-NAME
```

Requirements: runtime and tools (for example Python 3.9+, `ffmpeg`).

## Quick start

A run that needs no network, no model and no keys, and what it prints when it works:

```bash
python3 scripts/selftest.py
```

Then just talk to your agent: *"…"*

## Example

A real run, with its output quoted (mark trimmed parts with …) and a link to every file of it.

## How it works

## Honest status

What has been verified, on what, and what has not.

## What it will not do

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md). Security reports: [SECURITY.md](SECURITY.md).

## License

Apache-2.0. See [LICENSE](LICENSE).

<!-- more-from-author:start -->

## If it helped

A ⭐ on [millen-NAME](https://github.com/millennialdreamer/millen-NAME) is how other people find it. Questions, ideas, or what you made with it: [open a discussion](https://github.com/millennialdreamer/millen-NAME/discussions).

More from the same author:

- [millen-prism](https://github.com/millennialdreamer/millen-prism): rank social posts by save-rate instead of likes (Xiaohongshu, Bilibili, Douyin)
- [millen-cheaplane](https://github.com/millennialdreamer/millen-cheaplane): an MCP server that hands grunt work to cheap models and keeps your premium quota
- [millen-reels](https://github.com/millennialdreamer/millen-reels): three skills that make a short explainer video: structure, video, music
- [millen-plotreel](https://github.com/millennialdreamer/millen-plotreel): story structure and voiceover, line by line, from a one-line idea
- [millen-vfreel](https://github.com/millennialdreamer/millen-vfreel): a news topic in, a sourced vertical explainer video out (Remotion)
- [millen-tunereel](https://github.com/millennialdreamer/millen-tunereel): score a video with music that already exists
- [millen-mirage](https://github.com/millennialdreamer/millen-mirage): know when your browser automation is being throttled, before you are banned
- [millen-projtree](https://github.com/millennialdreamer/millen-projtree): break teams, goals and projects into trees where every node answers the same questions

<!-- more-from-author:end -->
