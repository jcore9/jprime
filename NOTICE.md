# Upstream attribution and third-party notices

jprime adapts skills, reference documents, scripts, and orchestration patterns from the upstream projects listed below. All inspected revisions and applicable licenses are recorded here.

## Inspected upstream revisions

| Project | Repository | Commit SHA | Commit date | License | How jprime uses it |
|---|---|---|---|---|---|
| Superpowers | `https://github.com/obra/superpowers` | `22f0b463e7a5e579904dd6211a520321035526f7` | 2026-11-03 | MIT | Core development lifecycle skills (`jprime-brainstorming`, `jprime-writing-plans`, `jprime-executing-plans`, `jprime-subagent-driven-development`, `jprime-dispatching-parallel-agents`, `jprime-test-driven-development`, `jprime-systematic-debugging`, `jprime-requesting-code-review`, `jprime-receiving-code-review`, `jprime-verification-before-completion`, `jprime-using-git-worktrees`, `jprime-finishing-a-development-branch`, `jprime-writing-skills`) and SDD scripts |
| Original pstack | `https://github.com/cursor/plugins` (`pstack/`) | `b7b93c36be9bcc36a74db438e0fd385d660bc559` | 2026-11-26 | MIT | `jprime-unslop`, `jprime-technical-writing`, `jprime-architect`, `jprime-engineering-principles` (24 principles plus `benchmark-checklist.md`), and code quality rules |
| Portable pstack | `https://github.com/backnotprop/pstack` | `c81f1bf680803f9e3f0cade6adb62593f43fb61f` | 2026-11-25 | MIT | Cross-checked mirror of pstack skills and portable plugin layout |
| t3-pstack | `https://github.com/chhoumann/t3-pstack` | `280a1ef4f390255c5d4db0782c93b50b1fd25fbd` | 2026-11-26 | MIT | Inspected for migration compatibility, model sheet format, and `deslop` / `thermo-nuclear-code-quality-review` patterns adapted into `jprime-code-quality` |
| tstack | `https://github.com/t3dotgg/tstack` | `11e37a74d0a6868c121cd0910ab2b3bd9873b92a` | 2026-11-11 | MIT | Bounded review loop (`sol-loop`) and three-model `council` patterns adapted into `jprime-independent-review` |
| T3 Code | `https://github.com/pingdotgg/t3code` | `411e49bd3fb3f9158ef7c3512c4e389989e3d342` | 2026-11-26 | MIT | Reference for MCP orchestration tool schemas, provider adapters, and skill discovery paths (no source code copied) |
| Agent Skills spec | `https://github.com/agentskills/agentskills` | `83021e2be457a9b6679148719c1f6074f0ad975e` | 2026-11-04 | Apache-2.0 | Reference for `SKILL.md` frontmatter and directory conventions (no source code copied) |

## Third-party licenses

### Superpowers (MIT License)

Copyright (c) 2025 Jesse Vincent

Permission is hereby granted, free of charge, to any person obtaining a copy of this software and associated documentation files (the "Software"), to deal in the Software without restriction, including without limitation the rights to use, copy, modify, merge, publish, distribute, sublicense, and/or sell copies of the Software, and to permit persons to whom the Software is furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM, OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE SOFTWARE.

### pstack and portable pstack (MIT License)

Copyright (c) 2026 Lauren Tan

Permission is hereby granted, free of charge, to any person obtaining a copy of this software and associated documentation files (the "Software"), to deal in the Software without restriction, including without limitation the rights to use, copy, modify, merge, publish, distribute, sublicense, and/or sell copies of the Software, and to permit persons to whom the Software is furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM, OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE SOFTWARE.

### t3-pstack (MIT License)

Copyright (c) 2026 Lauren Tan
Copyright (c) 2026 Michael Denyer
Copyright (c) 2026 Christian Bager Bach Houmann

Permission is hereby granted, free of charge, to any person obtaining a copy of this software and associated documentation files (the "Software"), to deal in the Software without restriction, including without limitation the rights to use, copy, modify, merge, publish, distribute, sublicense, and/or sell copies of the Software, and to permit persons to whom the Software is furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM, OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE SOFTWARE.

### tstack (MIT License)

Copyright (c) 2026 Theo Browne

Permission is hereby granted, free of charge, to any person obtaining a copy of this software and associated documentation files (the "Software"), to deal in the Software without restriction, including without limitation the rights to use, copy, modify, merge, publish, distribute, sublicense, and/or sell copies of the Software, and to permit persons to whom the Software is furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM, OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE SOFTWARE.
