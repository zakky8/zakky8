# Hi, I'm ZAKKY

I wear a lot of hats. I lead development and security, manage and moderate communities, and handle technical support. I build websites and bots, write docs, and I'm a beginner at mobile apps. That's the short list, and I pick up whatever a project needs. These days most of my time goes into security research and AI agents: how language models fail, how to measure it honestly, and how to build agents that stay within the limits you set.

My website is [teamzakky.com](https://teamzakky.com/). It has live demos of my projects, and a check that shows what can trick your AI agent.

## What I'm working on

Bug fixes in open-source projects. I test on Windows, where fewer people do. Open now: custom trial names in Ray Tune's results table ([ray#68647](https://github.com/ray-project/ray/pull/68647)), and a fix for AWS SAM builds that fail on Windows while Visual Studio is open ([aws-lambda-builders#982](https://github.com/aws/aws-lambda-builders/pull/982)).

## Projects

- **[deskhawk](https://github.com/zakky8/deskhawk)** ([site](https://zakky8.github.io/deskhawk/)): Open-source computer use tool for AI agents on Windows. It reads apps as text, clicks and types, and reports what changed after each step, with a stop key and an app limit. It is built and tested on Windows 11; macOS has run in CI only, Linux in CI and on virtual displays. Latest release: [v0.2.2](https://github.com/zakky8/deskhawk/releases/tag/v0.2.2).
- **[llm-jailbreak-taxonomy](https://github.com/zakky8/llm-jailbreak-taxonomy)** ([site](https://zakky8.github.io/llm-jailbreak-taxonomy/)): 40 jailbreak patterns in 10 categories, each tied to the safety assumption it breaks. It ships an evaluation harness; results so far are simulated and the live run is pending. The changelog lists the claims I retracted. Latest release: [v4.2.1](https://github.com/zakky8/llm-jailbreak-taxonomy/releases/tag/v4.2.1).
- **[TENET](https://github.com/zakky8/TENET)** ([site](https://zakky8.github.io/TENET/)): One AI agent that answers only with proof. A script compares every statement with a quote from your own files, letter for letter, and every tool call is checked before it runs. It needs no packages and works with Claude, OpenAI, a local model or none. Latest release: [v1.0.0](https://github.com/zakky8/TENET/releases/tag/v1.0.0).
- **[web-optimization](https://github.com/zakky8/web-optimization)** ([site](https://zakky8.github.io/web-optimization/)): Three.js and WebGL performance reference in 48 topics, from WebGPU and shaders to mobile, with sourced corrections to claims many tutorials repeat.
- **[mtproto-proxy-pro](https://github.com/zakky8/mtproto-proxy-pro)** ([site](https://zakky8.github.io/mtproto-proxy-pro/)): Free Telegram proxies that last. Each one has brought back a real answer from Telegram, three times in a row. The whole list is tested again every week, and computers inside Iran and Russia try to reach some of the proxies.

## Open source

<!-- oss-prs:start -->
- [aws/aws-lambda-builders#982](https://github.com/aws/aws-lambda-builders/pull/982): fix: skip Visual Studio's .vs folder when copying source (open since 2026-11-29)
- [tldr-pages/tldr#22489](https://github.com/tldr-pages/tldr/pull/22489): syft: add page (merged 2026-06-19)
- [tldr-pages/tldr#22490](https://github.com/tldr-pages/tldr/pull/22490): helmfile: add page (merged 2026-06-05)
- [tldr-pages/tldr#22461](https://github.com/tldr-pages/tldr/pull/22461): fc-scan: add page (merged 2026-06-03)
- [tldr-pages/tldr#22460](https://github.com/tldr-pages/tldr/pull/22460): pyinstaller: add page (merged 2026-06-02)
- [tldr-pages/tldr#22491](https://github.com/tldr-pages/tldr/pull/22491): kioclient: add page (merged 2026-05-26)
- [tldr-pages/tldr#22462](https://github.com/tldr-pages/tldr/pull/22462): dagger: add page (merged 2026-05-19)

<sub>Updated daily. Last checked 2026-12.</sub>
<!-- oss-prs:end -->

See [all my pull requests to other projects](https://github.com/search?q=author%3Azakky8+is%3Apr+-user%3Azakky8&type=pullrequests&s=created&o=desc).

## How I work

- Sources: official docs, changelogs, specs and live repos first.
- Claims stay unverified until two independent sources agree.
- Mistakes get corrected in public, in the changelog.
- Vendors hear about a vulnerability before anyone else.
- I publish attack mechanisms and keep working payloads private.
- The reviewer is right until shown otherwise.
