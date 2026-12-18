# Why a Jenkins build stopped before testing
**September 2025 · University DevSecOps exercise · Jenkins, GitHub, Node.js**

A Jenkins job checked out a Node.js training application from GitHub. The dependency installation step stopped with `npm: not found` and exit code 127. Tests, coverage and dependency auditing were skipped.

## What the log establishes

| Observation | Interpretation |
| --- | --- |
| Checkout completed | Jenkins could retrieve this revision. Changing Git credentials would not address the observed failure. |
| The shell could not find npm | The build environment could not resolve the executable. It may be absent or outside the job's PATH. |
| Later stages were skipped | There is no test result or dependency audit result for this run. |

## How I would verify a fix

1. Check `node --version` and `npm --version` on the agent executing the job. A working developer laptop tells us little about the agent.
2. Configure a project-compatible Node.js toolchain in the build agent and record the versions in the job log.
3. Rebuild the same revision. Check installation, tests, coverage and audit separately. Preserve failures so a failed check cannot silently pass.
4. Archive the test summary and audit output after reviewing them for sensitive information.

**Status** — The available run ends at the installation failure. The verification steps are proposed. A successful rerun remains unconfirmed.

*AI-assisted reconstruction of a coursework troubleshooting session. No source application or private logs are reproduced.*
