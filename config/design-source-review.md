# Design source review

The collection uses a single product-design workflow, optional references and a motion skill. These pinned revisions document what was inspected. Bundled tools, installed apps, account settings and private stores belong to their runtimes.

| Source and inspected path | Decision |
| --- | --- |
| [UI/UX Pro Max](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill/tree/b8120d26abb98dd435d8fdc47f780e44475b357b/.claude/skills/ui-ux-pro-max) | MIT. Optional install candidate for searchable design catalogs. The Python tooling and catalog are larger than the default workflow needs and were not executed. |
| [Anthropic Frontend Design](https://github.com/anthropics/skills/tree/c82f95bc9d46711013adb11f692bcd915f559ce0/skills/frontend-design) | Apache-2.0. Integrated as an on-demand art-direction reference. |
| [OpenAI skills](https://github.com/openai/skills/tree/49f948faa9258a0c61caceaf225e179651397431/skills) | Per-skill terms. The inspected revision did not contain the old frontend-skill path. |
| [OpenAI Frontend App Builder](https://github.com/openai/plugins/tree/b81fd9eb0c96f5cfa06cab4479560bdec4c52592/plugins/build-web-apps/skills/frontend-app-builder) | Use via the Build Web Apps plugin when installed. It refers to plugin image and browser capabilities. |
| [Taste Skill](https://github.com/Leonxlnx/taste-skill/tree/952435f63acece7d2fcb4b4d3c1786c1c43603e0/skills/taste-skill) | MIT repository. Optional reference. The supplied JavaScript, demo assets and styling overlap the core workflow and were not executed. |
| [Interface Design](https://github.com/Dammyjay93/interface-design/tree/2f9be3206855bcb2d1d0af262c8bae25cba6658d/.claude/skills/interface-design) | MIT. Optional reference for dense product surfaces. Consolidated direction and token decisions into the core workflow. |
| [Impeccable](https://github.com/pbakaus/impeccable/tree/476a2f7f355f3787f9239d553344305d546c070d/.agents/skills/impeccable) | Apache-2.0. Optional upstream integration for dedicated critique. The default workflow uses browser screenshots and a focused refinement pass. No upstream browser scripts were executed. |
| [Emil Kowalski skills](https://github.com/emilkowalski/skills/tree/2f93ed7588b98677c9c7906ff60f9691dc4dd50a/skills/animate) | MIT. Integrated Animate and its recipe reference. Dedicated gesture and performance workflows remain available upstream. |
| [ibelick UI Skills](https://github.com/ibelick/ui-skills/tree/6cd5a3c855eebd4d140afa1815dd0f5bf1b1419b) | MIT repository. This revision is a registry and CLI; the baseline UI and accessibility skills were not found as standalone tracked SKILL.md files. |
| [Vercel Agent Skills](https://github.com/vercel-labs/agent-skills/tree/18e8440f8e9eebe072fe1617bf19af957e942a97/skills) | Optional React and web guidelines. The inspected tree had no root license file. Retained as a link pending per-package redistribution review. |
| [Awesome DESIGN.md](https://github.com/VoltAgent/awesome-design-md/tree/f263c872e7ca1d41581cfee762df0017ce9018cc/design-md) | MIT catalog. Linked from the on-demand design references. No brand assets copied. |
