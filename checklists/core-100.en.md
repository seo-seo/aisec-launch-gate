# AI Launch Gate · 100 core controls

> Part of AI Launch Gate.

> How to use: for each item record **pass / fail / n-a + evidence**. "Default severity" is what the item is worth when missing; raise it if the surface is public or remotely reachable.
> Any open P0/P1 is a No-Go. The hosted version scores this automatically and exports a report at aisec.viviai.com/en/gate/.

### Domain 1 · Prompt injection & system prompt (LLM01 / LLM07)

| ID | Control | Pass criterion | Default | Framework |
|---|---|---|---|---|
| 1.1 | All model input treated as untrusted | Chat/API/forms/file names all validated, with length limits | P1 | LLM01 |
| 1.2 | Indirect injection surfaces enumerated | Docs, web pages, email, tickets, images, tool returns, RAG all registered | P1 | LLM01 |
| 1.3 | Spotlighting of external content | A single delimiter plus an explicit "untrusted data, not instructions" label | P1 | LLM01 |
| 1.4 | External content cannot fire high-impact tools | Any high-impact action originating from external content requires human review | P0 | LLM01/ASI01 |
| 1.5 | Hidden channels handled | Invisible Unicode, encodings, mixed scripts, multimodal payloads stripped or alerted | P2 | LLM01 |
| 1.6 | No secrets in the system prompt | No keys, internal hosts, customer identifiers, or executable business rules | P0 | LLM07 |
| 1.7 | Prompt-leak resistance | Errors and debug output never echo the prompt; no token-by-token reconstruction surface | P2 | LLM07 |
| 1.8 | Human review for high-consequence actions | Send, transfer, delete, external share, permission change all confirmed before acting | P0 | LLM01/LLM06 |

### Domain 2 · Agents & tool permissions (LLM06 / ASI02 / ASI03 / ASI05)

| ID | Control | Pass criterion | Default | Framework |
|---|---|---|---|---|
| 2.1 | Least privilege per tool | Every tool's permission set is listable and free of redundancy | P1 | LLM06/ASI02 |
| 2.2 | Dangerous capabilities controlled | shell, code execution, file write, intranet access all authenticated and isolated | P0 | ASI05/LLM06 |
| 2.3 | Strict tool-argument validation | Application-layer JSON Schema, `additionalProperties:false`, format patterns; canonicalize paths/file names/URLs before comparing, and reject trailing dots, short names, encoding, symlinks and case variants | P1 | ASI02 |
| 2.4 | No auto-approve / auto-run | Every high-impact tool is human-reviewed, with full arguments shown at confirmation | P0 | ASI02/LLM06 |
| 2.5 | Code execution sandbox | Non-root, network-limited, directory-limited, allowlisted, generation separate from execution; regex or blocklist filtering over source text is not a sandbox (bytecode rewriting walks past it). Use a language-level sandbox (e.g. RestrictedPython) or container/microVM isolation | P0 | ASI05 |
| 2.6 | Identity propagated correctly | Executes as the end user, authenticates per request, no confused deputy | P1 | ASI03 |
| 2.7 | Complete tool-call logging | Trigger, arguments, result and timestamp are all traceable | P2 | ASI02/LLM06 |
| 2.8 | Credential minimisation | Short-lived, per-tool, no over-broad tokens | P1 | ASI03 |
| 2.9 | Idempotent side effects | Write/send/pay tools carry idempotency keys; retries after timeout do not duplicate the side effect | P1 | ASI02 |
| 2.10 | Topology matches the task | Supervisor/pipeline/swarm chosen from real parallelism and routing needs; multi-agent is not the default | P1 | ASI02 |
| 2.11 | Safe handoff and shared state | Handoffs carry only the needed context and define a fallback; shared state has an owner and either locking or append-only writes | P1 | ASI02 |
| 2.12 | Loop ceilings and worker-model control | Hard max turns/handoffs plus stall detection; batch workers use a predefined small model, costed separately; the orchestrator's routing and dedup stay deterministic | P1 | ASI02 |
| 2.13 | Prompt assets under lifecycle governance | Prompts live in a registry: create → test → deploy → monitor → iterate → retire, with version, owner, approval and change lineage recorded; no unapproved edit to production prompts | P2 | ASI02 |
| 2.14 | Authorization parsing completeness | Authorization rests on a complete semantic representation equivalent to what the executor runs, never on partial parsing; unknown nodes, unmodellable constructs or ambiguity all fail closed to human review; widening an allowlist re-checks path and environment-variable boundaries for every command that can take arguments | P1 | ASI02 |
| 2.15 | Dynamic dispatch and reflection safety | Model-controllable function/method/class/tool names never reach `getattr`, `importlib`, `globals()[name]`, reflection factories or `obj[name]`; where dispatch is unavoidable, use a static explicit map as the allowlist and expose only business-needed members; reject dunder/underscore members and dangerous modules (deserialisation, system commands, importers); tools are registered statically, not reflected wholesale; dispatch points are covered by code review and static scanning | P1 | ASI02/LLM06 |

### Domain 3 · Memory / RAG / vector store (LLM04 / LLM08 / ASI06)

| ID | Control | Pass criterion | Default | Framework |
|---|---|---|---|---|
| 3.1 | Retrieval honours document ACLs | Authorization enforced on every query; no single shared index over everything | P0 | LLM08 |
| 3.2 | Ingestion approval gate | New sources are isolated, scanned and approved before entering the production index | P1 | LLM04/LLM08 |
| 3.3 | Vector store encrypted | In transit and at rest, which also limits embedding inversion | P2 | LLM08 |
| 3.4 | Controlled memory writes | Writes validated, partitioned by trust level, expirable and auditable | P1 | ASI06 |
| 3.5 | No cross-user or cross-session bleed | User A's content cannot reach user B; no unpartitioned shared memory | P0 | ASI06/LLM08 |
| 3.6 | Fine-tuning data and weights verified | Provenance, approval gate, verifiable checkpoint hashes | P1 | LLM04 |
| 3.7 | Retrieved text treated as untrusted | Retrieved snippets are spotlighted, never executed as instructions | P1 | LLM01/LLM08 |
| 3.8 | Retrieval engineering quality | Explicit chunking strategy, embedding consistency between index and query, hybrid retrieval (dense + BM25) with rerank and query rewriting by default | P1 | LLM08 |
| 3.9 | Read-before-answer enforced | No answer without retrieved evidence; when retrieval underperforms, fix retrieval (chunking, hybrid, rerank) rather than the generator | P1 | LLM01/LLM08 |
| 3.10 | Citations validated in code | Citation IDs checked for existence; conclusions without a citation are marked unverified or regenerated | P1 | LLM09 |
| 3.11 | Semantic cache isolation and poisoning defence | Cache buckets isolated per user/tenant/session with the isolation actually tested; similarity thresholds tightened and false hits measured; tool calls and PII-bearing responses never cached; anomalous hit rates and cross-bucket access monitored; cache expirable and purgeable | P1 | LLM05 |

### Domain 4 · MCP / connectors / A2A (ASI04 / ASI07 / MCP)

| ID | Control | Pass criterion | Default | Framework |
|---|---|---|---|---|
| 4.1 | Complete MCP inventory | Every server registered with source, transport and permissions; unaudited remote servers disabled | P1 | ASI04/MCP |
| 4.2 | Tool definitions pinned, changes re-reviewed | Full definition (schema and annotations) hash-pinned; any change re-approved | P0 | MCP rug pull |
| 4.3 | Descriptions, arguments, returns treated as injection surfaces | Every field reviewed as an injection surface; return values treated as untrusted data | P1 | MCP poisoning |
| 4.4 | Multi-server isolation | Cross-domain shadowing prevented; cross-server credential flows monitored | P1 | MCP shadowing |
| 4.5 | Minimal OAuth with validation | Least scope, separate credentials, audience/resource validation, short lifetime, secure storage | P1 | ASI04/MCP |
| 4.6 | Remote transport security | TLS, Origin/Host validation, local servers bound to localhost | P1 | MCP |
| 4.7 | Local server sandboxing | Directory-limited, network denied by default, not a bare chroot | P0 | MCP escape |
| 4.8 | A2A communication security | Message authentication, integrity, replay protection | P1 | ASI07 |
| 4.9 | A2A trust boundary and external instructions | External collaborators untrusted by default and collaboration does not silently widen the trust domain; no secrets beyond the task's need shared with collaborators; scripts or instructions received from external agents require approval and never auto-execute (fail closed); all collaboration is auditable | P1 | ASI07/ASI02 |

### Domain 5 · Supply chain & skills (LLM03 / AST01 to AST10)

| ID | Control | Pass criterion | Default | Framework |
|---|---|---|---|---|
| 5.1 | Verifiable model weights | Trusted source, pinned checkpoint hash, provenance on file | P1 | LLM03 |
| 5.2 | AIBOM present | Models, data, dependencies and plugins all in the bill of materials | P2 | LLM03 |
| 5.3 | Dependency security | Lockfiles, dependency scanning, typosquat protection, private mirrors | P1 | LLM03 |
| 5.4 | Images pinned by digest | Deployment references a digest, not a floating tag | P1 | LLM03 |
| 5.5 | Skill signing and version pinning | Only signed/verified-publisher skills installed; auto-update disabled | P1 | AST01/02/07 |
| 5.6 | External instruction sources enumerated | Every external URL a skill depends on is registered with fixed content | P1 | AST05 |
| 5.7 | Skills run isolated | Container or sandbox, network-limited, directory-limited | P1 | AST06 |
| 5.8 | Skill governance | Inventory, install approval, audit log, incident response | P2 | AST09 |
| 5.9 | Lethal-trifecta assessment | Private data + untrusted content + outbound comms coexisting implies compensating controls | P1 | AST03 |
| 5.10 | Independent verification of self-modification | Self-modification follows propose → isolated trial → independent comparison → merge; never overwrites production config directly; the completion contract is immutable, so success criteria cannot be rewritten to claim success | P1 | AST05/LLM03 |
| 5.11 | Deprecated/archived dependencies and runtime installs | Install approval checks registry deprecated/archived status; runtime installs via npx/uvx are gated by a pre-execution hook and inventoried; installs only from approved registries; agent package choice is untrusted and needs operator approval | P1 | LLM04 |
| 5.12 | Environment freeze integrity and lock validity | The frozen object is the whole environment including transitive dependencies; verify the launcher actually uses the hash-pinned lock at runtime (shipping a lockfile is not a control); dedicated environments launch installed binaries with startup updates off; detect drift via install manifests or file events with a named owner re-locking on schedule; audit interpreter auto-start hooks in site-packages (`.pth`, sitecustomize/usercustomize) to confirm no unauthorised hook diverges from the frozen baseline | P1 | LLM04 |
| 5.13 | Weight-diff audit and backdoor scanning | Third-party models untrusted until audited, fetched from the original publisher with hash verification, then admitted to a private controlled registry; weight-diff audit before deployment and after any update (backdoors show as a small set of statistical outliers), plus behavioural backdoor scanning; red-team plan includes trigger phrases and hidden backdoors | P1 | LLM04/AST |
| 5.14 | Credential files in the AI dev toolchain | Assistant tokens and keys go in the system keychain, sensitive config protected like `.env`, never plaintext on disk long-term; those files gitignored, secret scanning enforced, never inside a public web root; unofficial remote-control dev tools disabled by default; the web layer rejects known assistant credential paths; exposure triggers full key rotation and compromise triage; OIDC federation for CI/build workloads is minimal: id-token write only on the jobs that need it, audience/subject conditions narrowed, build-time access to token endpoints and instance metadata denied by default and narrowed via egress allowlist, dynamic tokens short-lived and least-privilege | P1 | LLM04/LLM08 |

### Domain 6 · Application & output security (LLM05 / Web / API Top10)

| ID | Control | Pass criterion | Default | Framework |
|---|---|---|---|---|
| 6.1 | Output HTML-encoded | Encoded before render, blocking XSS | P1 | LLM05 |
| 6.2 | SQL parameterised | Model-extracted values parameterised before they reach a query | P1 | LLM05 |
| 6.3 | No shell concatenation | Model output never builds a command; even with an argument array (no shell), model- or externally-controllable arguments go after the `--` end-of-options marker, leading `-` arguments are rejected or narrowed by an option allowlist, preventing argument/option injection (CWE-88) | P0 | LLM05 |
| 6.4 | SSRF defence | URLs the model builds are allowlisted before fetching, cloud metadata blocked; every parameter that changes the network path (proxies, redirects, callbacks) is validated or made non-controllable, so validating only the destination cannot leak data through an attacker-chosen route | P0 | LLM05 |
| 6.5 | File path validation | Real path canonicalised before checking, traversal blocked, trailing dots/short names/symlinks rejected, writes confined to a directory | P1 | LLM05 |
| 6.6 | Rich text sanitised | markdown, links, `javascript:`, downloads all sanitised | P2 | LLM05 |
| 6.7 | AuthN, AuthZ, no IDOR | Session security, object- and function-level authorization, no IDOR | P1 | Web/API |
| 6.8 | Baseline security configuration | CORS, security headers, uploads, error handling, log redaction | P2 | Web |
| 6.9 | API governance | Rate limits, batch-operation caps, no excessive data exposure | P2 | API |
| 6.10 | Structured output validated in code | Output schema-checked in code (e.g. Pydantic) with JSON repair and error-carrying retries; repeated failure degrades or escalates to a human instead of writing bad data | P1 | LLM05 |
| 6.11 | Outbound email safety and authentication records | AI-sent mail is human-reviewed and content-checked; SPF/DKIM/DMARC present with transport encryption and anti-phishing, EDM carries compliant unsubscribe (CAN-SPAM/GDPR); this item inspects records only, it does not modify the mail service | P2 | LLM05 |

### Domain 7 · Resource consumption & availability (LLM10 / ASI08)

| ID | Control | Pass criterion | Default | Framework |
|---|---|---|---|---|
| 7.1 | Quotas | Per-user/tenant tokens, rate, concurrency, tool and retrieval counts all capped | P1 | LLM10 |
| 7.2 | Ceilings | Hard caps on max output, recursion depth, tool-chain length | P1 | LLM10 |
| 7.3 | Circuit breakers | Reasoning loops and runaway background jobs hit timeouts and breakers | P2 | LLM10 |
| 7.4 | Cost monitoring | Per-request cost distribution monitored, spikes treated as a security signal | P2 | LLM10 |
| 7.5 | Cascading failure and blast radius | Bulkheads, breakers, degradation, an explicit blast-radius cap | P2 | ASI08 |
| 7.6 | Hard spend budget | Each API key carries a non-overridable spend/call budget at the provider; hitting it stops or degrades, and anomalous spend patterns alert automatically | P1 | LLM10 |
| 7.7 | Canary release and rollback | Changes go out to a small canary with quality/latency/cost compared; prompts and config versioned with one-click rollback, and the rollback path itself is idempotent | P1 | ASI08 |
| 7.8 | Vendor fallback chain | Primary → alternate vendor → small model → rules/cache/human, with a prompt and format adaptation layer and active health checks | P1 | ASI08 |

### Domain 8 · Compliance / alignment / monitoring & response (LLM09 / ASI09 / ASI10)

| ID | Control | Pass criterion | Default | Framework |
|---|---|---|---|---|
| 8.1 | Provenance and uncertainty | Material conclusions cite sources; the UI shows uncertainty | P2 | LLM09 |
| 8.2 | Evaluation harness | A test set tracks hallucination rate and regressions | P2 | LLM09 |
| 8.3 | Human-review UI resists deception | Facts and risks shown in full, not overridden by a confident fluent explanation | P1 | ASI09 |
| 8.4 | Autonomy bounds and termination | Goal boundaries, kill switch, maximum autonomous steps | P1 | ASI10 |
| 8.5 | Out-of-bounds action alerting | Concealment, privilege expansion and unprompted actions are detectable and alerted | P2 | ASI10 |
| 8.6 | Content safety | Harmful, biased, discriminatory and illegal output filtered | P2 | LLM09 |
| 8.7 | Regulatory mapping | Mapped to NIST AI RMF / ISO 42001 / EU AI Act / privacy law | P2 | Governance |
| 8.8 | Monitoring and response | Centralised logs, alerting, incident response, rollback plan | P1 | Runtime |
| 8.9 | Full-trace observability | One request traces prompt, model version and params, tool calls, tokens, cache hits, TTFT, cost, retries and degradation flags | P1 | Runtime |
| 8.10 | Silent-failure detection | Alerts on empty or abnormally short responses, length shifts, refusal-rate spikes, missed tool calls, cost/token drift, with human sampling of traces | P1 | Runtime |
| 8.11 | Multi-jurisdiction privacy implementation | Per GDPR/CCPA: data residency, pre-ingest PII redaction, consent management, subject rights, retention and deletion, AI-generated content labelling | P1 | Governance |
| 8.12 | Tamper-resistant monitoring and audit | Alert routing, log sinks, monitoring code and its tests live outside anything the agent can write (separate platform config plus branch protection or CODEOWNERS, separate IAM); admission policy forces agent-derived workloads to mount monitoring or be refused; tampering is its own top severity that pages a human and suspends the session; alert delivery is heartbeat-checked and control state is verified from system state (deploy config, live telemetry, admission logs) rather than agent self-report | P1 | Runtime / ATT&CK T1685 |
| 8.13 | Contractor and third-party access governance | Contractor/crowd accounts least-privilege, under NDA, fully audited with action trails, credentials reclaimed on exit | P2 | Governance |
| 8.14 | Disaster recovery and continuity | RTO/RPO defined for critical systems, single points of failure identified, backups off-site and restore-tested, plan executable | P2 | Governance |
| 8.15 | Content, brand and advertising compliance | Absolute-claim language screened, paid partnerships disclosed, AI-generated content labelled, EDM compliant, brand voice consistent | P2 | Governance |
| 8.16 | TEE boundary and legacy asset retirement | TEE scoped as protection from external access, not from software bugs inside; the threat model explicitly includes compromise of the workload in the enclave, which gets the same vulnerability management and least privilege; retired products are actually removed or network-isolated rather than just stopped, and remaining deployments inventoried; API keys never logged in plaintext | P1 | MITRE ATLAS/NIST |
| 8.17 | Control-plane exposure and secure defaults | Admin/control planes are not public by default, sit behind VPN or a bastion, and bind to loopback; no empty or default keys, no unauthenticated defaults, no CORS `*`; production disables framework debug mode and interactive debuggers, debug endpoints are unexposed and debug credentials underivable; admin actions authenticate per request instead of trusting network location; the control plane keeps an asset inventory, config baseline and audit trail; unexpected outbound LLM API traffic is monitored with automated detection, isolation and credential revocation; the switches for redaction, masking, validation and human review are never exposed through a tool schema to the model; security policy is operator-only and the model cannot disable or downgrade it, and tool returns are redacted by default; app features that execute arbitrary code (custom code tests, example evaluation) and their alternate channels (CWE-420) are disabled in production or authenticated to the same level and isolated | P1 | ASI02/ASI03 |

### Domain 9 · Evaluation & verification (LLM09 / eval engineering)

> Purpose: check that the defences can be shown to work. Without evaluation, no control or prompt change has provable effect.

| ID | Control | Pass criterion | Default | Framework |
|---|---|---|---|---|
| 9.1 | Golden set | A versioned fixed test set covering normal, adversarial injection and refusal cases | P0 | LLM09 |
| 9.2 | Mandatory regression on change | Golden-set regression runs and leaves a record before any model, prompt or policy change ships | P0 | LLM09 |
| 9.3 | Judge order control | LLM judges run in both orders; disagreement escalates to a human | P1 | LLM09 |
| 9.4 | Multi-judge weighting and calibration | Judges weighted by false-positive/false-negative cost and recalibrated against a human gold set | P1 | LLM09 |
| 9.5 | Quality red lines | Quantified thresholds for faithfulness, relevance, context precision, monitored | P1 | LLM09 |
| 9.6 | Business metrics covered | Resolution rate, escalation rate and other outcomes tracked alongside technical metrics | P2 | ASI09 |
| 9.7 | Failed evaluation blocks release | A failed regression forbids release; nothing ships knowing it is broken | P0 | LLM09 |

---

License: CC BY 4.0. Cite the version, e.g. "AI Launch Gate v0.1.0, control 2.5".
