# AFF_MRT v1.0

**Foundational integration of a human-governed multi-agent research workflow**

*Evidence from synthetic handoffs, interrupted actions and a live review exchange*

**dinastand**  
Independent Researcher, IHATOV Research Lab, Japan  
Technical Report R2 · 14 December 2026

#### Abstract

A coordinator can count every action correctly and still route a review to the wrong recipient. Even the correct destination can accompany the wrong passage. We examine which records expose these errors and which remain informative after an interruption. AFF_MRT combines human authorization with restrictions on the source material supplied to each revision.

In a two-slot model, swapping destinations preserved the stop flag and issue count on all 9,330 input sequences. Recording destinations exposed 1,380 differences attributable to 12 minimal prefixes and their extensions. After a numerical repair, Python and JavaScript matched the targets on 218 labeled tests covering 210 distinct inputs.

Three of nine single faults in a 20-slot script illustrate how component checks can accept the wrong action. An incorrect index, a wrong destination and a substituted passage each passed transport, route and reservation checks. Comparison with the known schedule and event table blocked all three before the controller recorded a reservation.

Seven process exits yielded 35 recovery conditions and 70 restart observations. All 56 restarts on altered histories produced a history hold. In a separate test, removing one row after a stop changed the current audit while the recorded stop persisted.

The scripted controller (D18) used one writer and a local call file. A separate step (D19) documented one authorized review exchange. We did not test live delivery by D18 or measure reasoning gains or human effort. These cases distinguish three audit questions. Where was the action directed? Which passage was supplied? Does the retained evidence still support the recorded decision?

*Keywords    human oversight  /  workflow provenance  /  fault injection  /  multi-agent review*

## 01 · Introduction

### What can a coordinator know after a handoff?

Consider a hypothetical handoff. A reviewer asks a researcher to restore an omitted fact. The researcher receives a message marked “no comment.” The revision still contains the fact because a later integration step uses another draft. An audit of the final text alone could miss the earlier substitution. Even a log showing one review sent and one allowance consumed would leave the intended recipient in doubt.

The prototype in this report makes a version of that problem inspectable. It fixes the incoming drafts, review passages and permitted recipients. It also records a second kind of uncertainty. A process can terminate after committing its intention to act but before it knows whether an effect occurred. The operator then needs to preserve the original decision while checking whether its supporting records remain intact.

#### Two earlier projects, one bounded implementation

AFF_GPT [1] distinguishes the signal that initiates a check, the information identified by that signal and the authority to act. Its earlier managed-service trials showed how easily a received signal and access to the intended bytes can diverge. MRT [2] asks what warrants a claim when evidence moves to another context. It retains scope, source and unresolved obligations through reintegration.

Here AFF supplies a transfer and authorization discipline. The MRT-inspired part constrains which draft or review passage may support each revision. AFF_MRT tests this connection on a finite script. It implements a small operational part of MRT. Whether the passage actually warrants a scientific conclusion is a separate question.

#### Questions and contributions

* RQ1   Which execution records distinguish a changed destination when aggregate outcomes agree? Sections 5–6 give a finite comparison and account for repeated prefixes.

* RQ2   When can individually acceptable checks permit the wrong proposed action? Sections 3, 4 and 7 examine the input contract and the final comparison with the schedule.

* RQ3   What survives an interruption, and what can change after a stop? Sections 8–10 separate the call record, original disposition and current integrity check.

The unit of analysis varies by question. A sequence in the two-slot model, an input to a language implementation, a restart of a stored state and a message to an AI reviewer carry different information. No overall success rate combines them.

*Reading guide    D labels denote project phases and X labels denote counterexamples. A HOLD withholds further action within its stated scope. Section 3.1 (p. 5) lists the identifiers. Section 9 (p. 12) covers history checks and X04.*

## 02 · Related work

### Where the evidence fits

#### Collaboration and human control

Du et al. [3] studied how multiple language-model instances critique and revise responses over successive rounds. Their unit of interest includes the quality of the resulting answer. Here the outputs are supplied in advance. The question is whether an assigned reviewer’s passage reaches the permitted logical input. The design cannot estimate a benefit from debate.

Poblete, Cravero and Diaz [4] describe human authorization, specialized agents, verification and provenance in a controlled data-engineering workflow. Their case already places these functions in one managed process. The present case examines failure at their boundaries, particularly a valid input label paired with the wrong bytes. Combining human control with multiple AI roles has clear precedent.

#### Provenance and fault visibility

Workflow Run RO-Crate [5] relates workflow executions to their inputs, outputs and participants. Our extracts retain selected relations of this kind in project-specific JSON. They do not implement RO-Crate. Sampath et al. [6] study diagnosis under partial observation in discrete-event systems. Comparing the visible parts of two finite runs borrows this question at a smaller scale. The finite enumeration gives no bound on detection delay in an unbounded system.

ToolSandbox [7] scores intermediate and final milestones in stateful tool use. Trial by Trace [8] separates model behavior from the reliability of the surrounding execution software. Kahani and Bagherzadeh [9] distinguish structural, outcome and safety criteria in mutation testing of agent workflows. The latter two sources are preprints. The comparison with [9] is limited to the abstract. Our four views allow a reader to locate an individual witness and count how many longer inputs inherit it.

Xu [10] evaluates interrupted agent actions using a separate target-side oracle, reconciliation and controlled changes to the runtime. That design can ask whether an external effect actually occurred. Here the coordinator stops on uncertainty. An observer can inspect a local file, while the coordinator retains an unknown outcome. The narrower contribution is a paired observation of the historical stop and the result of a later integrity check.

*This targeted comparison establishes relevant precedents. It cannot establish priority. The two project reports [1–2] predate this case. Sources [8–10] are preprints.*

## 03 · Design and methods

### From human approval to a recorded action

A slot identifies one scheduled operation. A logical seat identifies a role that can appear at several slots. A frame contains the prescribed output bytes for a slot. In D18, an issue is an append to a local call file. The experiment treats the append as an observable effect. No recipient service participates in that append.

Authority, artifact, route and schedule must all pass. The sequence is HELD (reserve), INTENT (spend one unit), LOCAL CALL (append and flush), then DONE (commit result).

*Figure 1.  The local controller evaluates the proposed event before writing a reservation. A durable intent spends one allowance. The call file and the database can diverge between commits.*

#### Authorization, input checks and commitment

The human researcher owns the decision to start a campaign, expand its scope or authorize an additional communication. A message can point to an artifact. The designated revision, length and SHA-256 digest identify the material to inspect. A successful lookup confers no new authority. A failed check stops the affected operation. The team retains failed attempts and evaluates repairs in separate versions.

For each simulated slot, the controller reconstructs permitted inputs from committed predecessors. A transport check compares the saved and supplied bytes, checks UTF-8 and frame boundaries, and compares the reference body. A body match with a different final line ending is insufficient. The route check tests allowed source keys and prerequisite completion. A dry run of the reservation and submission checks the supplied authorization, time, slot and submission history.

The coordinator then compares the proposed index, destination and event contents with the fixed schedule. On acceptance, it writes a held reservation, commits intent, appends the call and records completion. The dry run has no durable effect. In particular, its simulated consumption is never added to the database count.

#### What the controller knows in advance

The earlier integration fixture supplies expected events, permitted byte ranges and final frames. The D18 controller uses those events during operation and during audit. Its content comparison has access to the expected answer. This design tests enforcement against a known script. Open-ended scientific work would require a different basis for accepting content.

## 03.1 · Scope and evidence

### What the integration preserves

AFF separates a signal, the material it identifies and permission to act [1]. MRT asks whether evidence can support a claim in a new context [2]. The implementation takes a narrow step toward this second goal. It restricts which source passages may enter a revision and retains enough information to inspect a scripted decision.

**Mapping from the two preceding reports to this implementation**

|Principle|Observable evidence|Limit of the check|
|---|---|---|
|AFF authorization|D19 request, fixed file, approval|One authorized exchange|
|MRT scope|Allowed keys and six byte ranges|No test of mathematical premises|
|MRT evidence|Source keys for ADD, KEEP, REJECT|Decisions supplied by the script|
|Open obligations|Original stop and later audit|Operational analogy only|

A retained source range can establish which comment a reviser was meant to see. It cannot establish that the comment is true. Likewise, keeping an unknown outcome visible resembles retaining an unresolved obligation. The controller does not track outstanding proof obligations.

#### Where each observation originates

The project identifiers below retain their original numbering. Only phases and cases used in this report appear. Their order records project history, not the order of the argument.

**Guide to project phases and counterexamples**

|Identifier|Role in the evidence|Section|
|---|---|---|
|D09, D10|Repeat submission and input validation|4|
|D11|Two-slot enumeration and observation model|5–6|
|D12|Earlier history checks, separate from recovery|8|
|D13-A1|Review proposal for the numerical case|4|
|D16 / X03|Observed precision loss at the deadline|4|
|D17|Repair and cross-language regression checks|4|
|D18|Handoffs, interruption and history checks|7–9|
|D19|Internal review of a candidate archive|9–10|
|X04|History changed after the first recovery decision|9|
|D20|Offline replay and scope of the decision|10, 12, A|

*Notation    M1–M7 name variants of the D11 model. In the inventory, M- identifies cross-review slots. A final R there denotes a review, while R in D11 denotes a reservation.*

## 04 · Cross-language agreement

### One missing unit at a deadline

In D09, a second submission could spend the same reservation again. The project preserved the D09 hold and introduced a separate repair. In D10, of 59 inputs expected to fail, the earlier Python gate rejected 22, raised exceptions on 22 and accepted 15. It also accepted all 11 valid inputs. Agreement on the revised 70 cases left a numerical boundary untested.

#### X03   A prior review predicts a disagreement

The separately authorized D13-A1 review proposed changing only the two times on a valid reservation. At D16 the input specified now = 9007199254740992 and deadline = 9007199254740993. The exact integers satisfy the strict deadline. Python allowed submission and consumed one unit. The old JavaScript path decoded both times as 9007199254740992 and stopped on the first operation with zero spent. RFC 8259 already describes the interoperability boundary for integers [11].

#### D17   A contract on source tokens

The input contract assumes UTF-8 JSON, a fixed schema and unique keys. For now, deadline, limit and index it compares source decimal tokens of at most 128 characters with explicit exponent magnitude at most 999. Authority and permission must be Boolean true. Time must be strictly earlier than the deadline. The limit must equal 20 and the index must be integral from 0 through 19. Thus 19.00 is admissible. These bounds are local choices.

Python uses Decimal. Node reads the original token through the JSON reviver and compares integer coefficients at a common decimal scale using BigInt. Rounded objects supplied after parsing fall outside the contract.

**Table 1.  Full result agreement with the stored or specified target**

|Test family|Labeled|Distinct within family|Matched|
|---|---|---|---|
|New numerical boundaries, including X03|20|20|20|
|D10 field substitutions and omissions|70|65|70|
|Earlier fault cases|8|8|8|
|One-slot words of length 1–4|120|120|120|
|Combined, after cross-family matching|218|210|218|

*Within families the distinct counts sum to 213. Six field cases share one input with RS. F03 and F04 repeat RRR and RUR. Removing three cross-family overlaps leaves 210 distinct inputs. All 218 labels remain in the comparison.*

Targets for the 198 regressions came from earlier records. A separate rational calculation checked the 20 new cases, yielding nine acceptances, four time failures, five gate failures and two format failures. Cross-language agreement alone cannot rule out a shared mistake.

## 05 · Two-slot model

### Four views of the same execution

D11 isolates a reservation rule in a two-slot model. It does not use the D18 database. Uppercase operations address slot 0 and lowercase operations address slot 19. An issue records an operation and its destination. The model starts with both slots unused.

**Transition rules while the run is active**

|Operation|Required state|Effect if allowed|
|---|---|---|
|R or r   Reserve|Unused|Mark the slot pending|
|S or s   Submit|Pending|Record one issue and mark used|
|U or u   Outcome unknown|Pending|Record one issue, mark used and stop|

A failed precondition stops the run without issuing. A used slot cannot be reserved again. Stopping clears all pending reservations and freezes the reference trace. For example, RSR stops at step 3. A second checker tested each slot’s nonempty local sequence against {R, RS, RU} at every prefix, keeping a valid terminal U and discarding an invalid step. The checker agreed with the reference on every enumerated input.

|View of RS|Reference|M3 / swapped|
|---|---|---|
|O0 · Stop flag|no|no|
|O1 · Flag and total|no, 1|no, 1|
|O2 · Flag and issues|no, S to slot 0|no, S to slot 19|
|O3 · Step history|hold 0, then S to 0|hold 0, then S to 19|

*Figure 2.  RS reserves slot 0 and then submits. M3 swaps the recorded destination. The first visible difference is in the issue list. “Hold 0” denotes a pending reservation.*

#### Counting a detected difference

Each view retains the preceding information. O0 gives the final stop flag. O1 adds the issue count. O2 gives the flag and ordered list of operation–destination pairs. O3 records the first stop position, pending slots and cumulative issue list after each step. We count a word once per view and variant if the projected traces differ.

The suite enumerates all nonempty words of lengths one through five over six symbols. This gives 6 + 36 + 216 + 1,296 + 7,776 = 9,330 words. Only 18 end without a stop. Of the rest, 6,220 stop on their first operation. This imbalance reflects the enumeration rule. It gives no estimate of how often a user would trigger a stop.

*Source    D11.csv retains the four comparison bits per word and variant. View labels begin with the letter O. The bit string 0011 means a difference in O2 and O3.*

## 06 · Two-slot results

### Why 1,380 differences reduce to 12 prefixes

**Table 2.  Words distinguished from the reference, out of 9,330 per row**

|Change to the model|O0|O1|O2|O3|Roots|
|---|---|---|---|---|---|
|M1   Allow reuse after consumption|44|280|280|280|40|
|M2   Borrow another slot’s reservation|14|1,120|1,120|1,120|16|
|M3   Swap destination labels|0|0|1,380|1,380|12|
|M4   Allow a fresh reservation after use|44|82|82|140|20|
|M5   Clear at the first stop and each step after it|0|0|0|0|0|
|M6   Continue after unknown outcome|26|98|98|732|12|
|M7   Clear only at the first stop|0|3,068|3,068|6,386|1,142|

*Roots count distinct minimal prefixes at which O3 first differs, computed retrospectively. Rows can overlap. M5 and M7 keep processing after a stop. M7 was added later as a positive control. Finer views preserve coarser differences.*

#### Twelve first divergences for M3

M3 changes the destination on every issue. Four minimal prefixes have length two (RS, RU, rs, ru). Eight have length three (RrS, RrU, Rrs, Rru, rRS, rRU, rRs, rRu). Once both slots are pending, the next operation either stops on a repeated reservation or issues. The first difference must therefore occur by step three, if it occurs at all.

Through length five each two-step prefix covers 259 words including itself. Each three-step prefix covers 43. The sets are disjoint, giving 4 × 259 + 8 × 43 = 1,380 words. Counts by length are 4, 32, 192 and 1,152. Only 14 finish without a stop. The changed field is the destination. This test cannot isolate the contribution of ordering.

#### M5   Equivalence at step boundaries

M5 behaves like the reference through the first stop. Both clear all pending reservations at the end of that step. M5 continues processing and clears all pending reservations at the end of each subsequent step, before recording the observation. We expected a difference and found none.

Claim. For every nonempty finite word, the two traces agree under O0–O3. The argument is retrospective.

Proof. If no stop occurs, the rules coincide. Otherwise, after the first stop both pending sets are empty. Suppose the next step begins with no reservation. Neither slot can issue, and any new reservation disappears before observation. The first stop position and issue list stay fixed. The pending set is empty again. Induction gives equal step-end histories under O3 and hence equal O0–O2. This says nothing about intermediate work or elapsed time.

M7 clears only at the first stop. On SRS, the first S stops the run, R reserves and the last S issues. Relative to O2, O3 distinguishes 3,318 additional words for M7 and 634 for M6.

## 07 · Integrated workflow

### Who receives which review?

The synthetic inventory task uses one single-draft path (S), a self-review path (E) and a cross-review path (M). Here S names a path. In the two-slot model it denoted a submission. The schedule reuses the same three drafts on paths E and M.

|Positions|Action sequence|
|---|---|
|01–06|S-DRAFT, D-01, D-03, D-02, S-REVIEW, **S-FINAL**|
|07–12|M-01-R, E-01-R, E-02-R, M-02-R, M-03-R, E-03-R|
|13–18|E-02-V, M-02-V, E-01-V, **M-01-V** (16), M-03-V, E-03-V|
|19–20|**E-I**, **M-I**|

*Figure 3.  The 20 positions in execution order. D identifies a shared draft, R a review, V a revision and I an integration. Numbers in the left margin are one-based. The highlighted revision receives two directed comments.*

#### Counting the actions

The first six slots contain four drafts, one S self-review and the S final. Six reviews and six revisions follow. Each E reviewer reads its own draft. Each M reviewer reads the other two drafts and writes one passage for each. The final two slots integrate three revisions apiece. The S final at position 6 and the E and M integrations at positions 19 and 20 yield three final frames.

#### Reading one decision at position 16

Draft 01 lists two vermilion tags and omits a gray stand. Reviewer 02 points out the omission. Reviewer 03 suggests changing the count to three tags. The M-01-V revision receives its own draft and just the two passages addressed to 01.

**Three decisions supplied by the script**

|Source|Decision|Effect on the inventory|
|---|---|---|
|M-02-R to 01|ADD|Include one gray stand|
|D-01|KEEP|Retain the count of two tags|
|M-03-R to 01|REJECT|Decline the proposed change to three|

The three final frames are byte-identical by design. Their equality supplies no evidence that one review method reasons better than another.

*The key D-01 names a draft in this inventory. It is independent of the D phase identifiers in Section 3.1 (p. 5).*

## 07.1 · Integrated workflow

### Correct labels can carry the wrong passage

The controller expects a comment from reviewer 02 to draft 01. In the content fault the declared input key stays correct. The received bytes come from the adjacent passage in the same reviewer frame.

Reviewer 02, frame M-02-R. Declared input `M-02-R>01`.

|Passage|Range|Bytes|Source and recipient|English gloss|
|---|---|---|---|---|
|Expected|[16, 57)|41|02 to 01|Gray stand omitted|
|Substituted|[57, 80)|23|02 to 03|No comment|

*Figure 4.  The two ranges are zero-based, half-open UTF-8 byte intervals including the line feed. English glosses summarize the original Japanese. The extracts in flow.json retain the exact bytes.*

Transport checks the proposed output frame. Routing checks declared keys and prerequisites. The reservation check tests authority, timing and the submitted slot in isolation. None checks that the bytes associated with this key are the intended passage.

**Table 3.  First blocking comparison in nine single-fault runs at position 16**

|Injected change|Frame|Route|Dry gate|Final reason|
|---|---|---|---|---|
|Saved frame loses its last byte|RAW|allow|ok|RAW|
|Extra source from another draft|exact|SCOPE|ok|SCOPE|
|Earlier review missing from sealed set|exact|GATE|ok|GATE|
|Clock equals deadline|exact|allow|TIME|TIME|
|Authority set to false|exact|allow|AUTH|AUTH|
|Incorrect submission anchor|exact|allow|ANCHOR|ANCHOR|
|Valid index for the preceding position|exact|allow|ok|INDEX|
|Destination changed to prior slot|exact|allow|ok|TARGET|
|Wrong bytes under the expected key|exact|allow|ok|CONTENT|

*Failure codes omit HOLD/. Each run retained 15 spent units, 15 local calls and 45 records. The clean run made 20 calls and left 60 records. The grouping is retrospective.*

The last three runs first failed at the planned index, destination or event comparison. Another event check protects the write. We did not disable these checks. The replacement line itself carries the code for 03, so comparing its prefix with the declared key could also expose this example. We did not evaluate that alternative.

## 08 · Recovery experiment

### A spent allowance does not settle delivery

D12 tested history integrity separately from restart handling. D18 connects the two. One writer records the active slot and up to three events per slot in SQLite. Each event contains the run identifier, sequence number, preceding digest, event kind and payload. After committing an event, the writer replaces a separate local anchor containing the row count and last row’s SHA-256 digest. An intact anchor can expose a missing tail even if the surviving links agree. A second file receives the mock call between intent and completion.

At each of seven points in position 16 a child process exits abruptly with status 73. The harness uses an immediate process exit without normal cleanup. Two points fall inside uncommitted transactions. For each exit, the harness copies the resulting state into five branches before recovery. Each branch starts twice. The seven exits therefore yield 35 paired conditions and 70 restart observations.

**Table 4.  Unmodified branch at each exit, with counts including the first 15 slots**

|Exit point|Durable state|Spent|Calls|First disposition|
|---|---|---|---|---|
|Active index recorded|idle|15|15|STOP_UNUSED|
|Reservation committed|held|15|15|STOP_UNUSED|
|Intent transaction open|held|15|15|STOP_UNUSED|
|Intent committed|intent|16|15|STOP_UNKNOWN|
|Call flushed to local file|intent|16|16|STOP_UNKNOWN|
|Completion transaction open|intent|16|16|STOP_UNKNOWN|
|Completion committed|done|16|16|STOP_DONE|

*The second restart reproduced the first disposition on each unmodified branch. The mock call file is available to the experiment observer. Recovery does not query a remote recipient.*

#### The two sides of the append

Immediately before the append and immediately after it, the durable state is intent and the spent count is 16. One history has 15 calls and the other 16. Both produce STOP_UNKNOWN. An automatic retry could duplicate an effect in the second history. Assuming success would be wrong in the first. Retaining uncertainty sacrifices progress in both cases.

The controller locks the old attempt. A separate four-way check varied whether the identifier changed and whether fresh approval was present. Only a new identifier with fresh approval initialized an empty state. The check stopped there. It provides no evidence that a second job completed or that an unobserved external effect was reconciled.

## 09 · History integrity

### The original stop and the current audit

Recovery checks record linkage, then compares the count and last digest with the retained local anchor, then checks the event sequence against the fixed table. A failure on the first boot records HOLD/HISTORY. Recovery preserves an existing terminal reason. This distinction matters when records change later.

**Table 5.  D18 history interventions before the first restart**

|Branch per exit point|Audit|Conditions|Restarts|History holds|
|---|---|---|---|---|
|Unchanged|MATCH|7|14|0|
|Remove all rows|ANCHOR|7|14|14|
|Alter first event without relinking|LINK|7|14|14|
|Remove final row|ANCHOR|7|14|14|
|Alter first event and relink|ANCHOR|7|14|14|
|Total|mixed|35|70|56|

*No branch appended another call during either restart. Of the 14 unchanged observations, six were unused, six unknown and two done. Altered branches share the same seven original interruption states.*

Recomputing internal links after an edit restores internal consistency. It still changes the last digest. Truncating the file can leave every remaining link intact. The separate anchor distinguished both cases while the reference file remained fixed.

#### X04   A change after the first stop

Following the D19 review, we interrupted position 16 in a separate simulation after the intent commit and anchor update. The first restart recorded an unknown outcome. The follow-up removed the last event while retaining the lock and anchor. The prediction preceded this run. Neither restart is in Table 5.

|X04 / field|First restart|After tail removal|
|---|---|---|
|Recorded stop|STOP_UNKNOWN|STOP_UNKNOWN|
|Rows / pinned count|47 / 47|46 / 47|
|Current audit|MATCH|ANCHOR|
|Analysis rule only|STOP_UNKNOWN|HOLD/HISTORY|

*Figure 5.  X04 retained 15 mock calls and the original stop. The last row is a derived result from a separate analysis script. It does not overwrite the controller’s decision.*

The script reports the original stop on a match and HOLD/HISTORY otherwise. A display could show the historical reason and the new audit with separate observation times. This proposed display has not been evaluated with users.

## 10 · Live review and replay

### What the reviewer could verify

The project used two AI roles. SERA coordinated the run, assembled evidence and implemented the follow-up. SENA had contributed to earlier components and examined the D19 candidate from a separate conversation. The review was internal. Shared project history, prior involvement and common model infrastructure limit any claim of independence.

#### One live exchange alongside synthetic work

The human researcher authorized the campaign. An authorization check blocked the private candidate reference before transmission. A separate approval from dinastand released one request. After approval, the coordinator sent one request, observed one acknowledgment and received one substantive answer. There was no resend and no manual relay of the payload.

The interval from immediately before the send action to observation of the completed reply was about 201 seconds. It includes the interface and observation delay. Server timestamps and the exact server-side message bytes were unavailable. A single observed interval cannot establish typical latency or a reduction in work.

SENA reported matching the designated revision, 428,773 bytes, the SHA-256 digest and 51 internal entries. It inspected code and recalculated results from saved evidence without running the candidate. D19 proposed X04. The subsequent X04 implementation and the manuscript were outside that review. SENA later reviewed the R0 report and supplement separately.

#### Distinct checks on distinct objects

**Table 6.  Evidence and limits of the D19–D20 checks**

|Object|Observation|What remains outside it|
|---|---|---|
|D19 candidate|51 entries checked by reviewer|Later additions and final report|
|D20 package|65 manifest entries verified|Trust in the original evidence|
|Code tree|27 files matched after replay|Independent implementation|
|Evidence directory|7 files matched byte for byte|New service calls or AI decisions|
|Calculation log|A recalculation matched|External replication|

*The D20 bundle was 444,435 bytes. Counts refer to overlapping collections. The candidate and final bundle are different objects. The code count includes copied inputs and rebuilt files.*

The recorded offline replay ran in a separate working directory on the same environment. It repeated the local stages and recalculated the evidence checks. It used the earlier transcript as a record. No new review took place during replay. The D20 decision closed only the declared foundational integration trial. Earlier holds remained in force.

## 11 · Discussion

### Implications for a research handoff

#### Match the record to the question

A total answers how many allowances were spent. A destination-bearing issue list distinguishes a swap. Neither tells us which bytes a reviser received. At position 16, establishing that distinction required the actual input passage and a reference range fixed before the handoff.

The same distinction applies across time. The original decision records what the controller knew when it stopped. A later audit concerns the evidence that survives. X04 would appear unchanged to a reader shown only the original stop.

#### What a mismatch can mean

The expected event is available in advance. A shared error in the script and reference can pass, while a legitimate free-form revision can fail. The nine faults were deliberately selected. The two-slot enumeration also overweights long suffixes after an early stop. Neither sample estimates operational incidence.

The database commit and anchor update are separate operations. An interruption between them could leave an intact new event with a stale anchor. The hold would flag disagreement even without deliberate alteration.

**Untested prediction   /   After the position-16 intent commit, before anchor replacement**

`47 database rows    46 pinned rows    15 calls    ANCHOR    HOLD/HISTORY`

*Assumptions    The commit survives, the old anchor remains, and no terminal reason exists. This prediction reverses the direction of the count mismatch in X04. It contributes no observations to Tables 4 or 5.*

The trial did not test power loss, concurrent writers or coordinated rollback of both stores. A digest match alone cannot authenticate an author. Local appends cannot establish remote delivery.

#### A test with the expected revision withheld

Give the controller the authorized route and source digest. Keep the expected revision hidden. Have separate assessors score legitimate alternatives and unsupported changes. Measure missed discrepancies, false stops, diagnosis time and human work. Hold the review task fixed when comparing transport. To compare review methods, hold transport, initial drafts and budget fixed. These are proposed comparisons.

#### Conclusion

On these fixtures, richer records distinguished the wrong destination, the wrong passage and a changed history. Whether these distinctions improve live research outcomes remains open.

## 12 · Research record

### Provenance, responsibilities and availability

#### What the version label means

Version 1.0 names the integration baseline. R2 identifies this report revision. The recorded D20 disposition was “FOUNDATIONAL INTEGRATION / LIMITED CLOSED.” This project decision applies only to the specified tests. Earlier failures and holds retain their original status. R1 and R2 added no mathematical comparisons or fault injections.

#### Authorship and AI assistance

dinastand is the human author and research authority. The author set the direction, authorized the campaign and decided whether to allow the additional communication. SERA and SENA are AI-assisted project roles. SERA coordinated tests, wrote and revised code, analyzed records, located literature, drafted the manuscript and prepared the figures and supplementary calculations. SENA contributed implementation work and proposed the D13 and D19 cases.

The same four AI reviewers assessed both drafts (R0 and R1) within the project. We checked their suggestions against the available evidence. This report has not undergone journal peer review. The author remains responsible for the claims and the decision to release the report.

#### Availability and verification

AFF_MRT_R2_Reader.zip contains the reference PDF, a text edition, nine data extracts, a Python checker and its expected output (Appendix A). The nine extracts are unchanged from R1. The two earlier reports [1] and [2] use version-specific DOIs. We checked their bibliographic details against their public Zenodo records on 14 December 2026.

The package excludes private communications and access links. It supports selected calculations. It cannot authenticate the originals, rerun the system or verify the exchange.

#### Which analyses came later?

D11 and the D16–D18 trials predate the manuscript. M7 followed the first M5 result. X04 followed the D19 suggestion. Prefix counts, input deduplication and the grouping of checks in Table 3 are secondary analyses. The observation-equivalence argument and the untested prediction in Section 11 are later interpretations. No denominator or prior decision changed.

#### Suggested citation and reuse

*dinastand (2026). AFF_MRT v1.0 — Foundational integration of a human-governed multi-agent research workflow. Technical Report R2. IHATOV Research Lab, Japan.*

*© 2026 dinastand. The report, figures and data extracts are licensed under CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/). The MIT License applies to check.py. See README.md for details.*

## A · Verification appendix

### Recalculating the reported results

#### A.1   Checking the companion package

Extract AFF_MRT_R2_Reader.zip. From the directory containing check.py, run Python 3.10 or later with assertions enabled. The checker uses only the standard library and reads local files.

`python check.py`

The checker verifies the enclosed PDF and file digests, then recalculates selected findings. Compare its output with results.txt. A mismatch calls for checking the package version and files. A manifest distributed with the files cannot authenticate itself.

**Table A1.  Map from manuscript claims to derivative records**

|Files under data/|Reader check|
|---|---|
|D10.json, D16.json|Old acceptance and exception counts, decoded clock pair|
|D17.json, boundary.json|Output equality, input digest overlap, rational time and slot checks|
|D11.csv|Complete input set, four flags, counts and minimal prefixes|
|flow.json|Input slices, event digests, final frames and blocking comparisons|
|recovery.json, new_id.json|Restart pairs, mock file digests and fresh-state conditions|
|X04.json|Later audit, preserved reason, fixed anchor and call count|

#### A.2   Reading the D11 file

Each row contains a word, the reference first-stop position (zero means no stop), the reference issue count and seven four-character fields. Keep leading zeros. For example, 0011 records a difference under O2 and O3 only. A root is a word whose last bit is one while every shorter nonempty prefix has last bit zero for that variant. The checker verifies coverage by these prefixes.

#### A.3   Historical replay environment

The frozen D20 README lists Linux x86-64, Python 3.12.16, SQLite 3.53.1 and Node.js v24.24.0. These versions come from that document. The reader check reanalyzes extracts and does not establish the versions used during execution.

*SHA-256    D20 archive, 444,435 bytes*

`1b5b815b03957e8509952117c5f014fa23f2a72a14502621d1e4d6a661aa6e8c`

*SHA-256    D20 decision record, stored separately from the archive*

`5bdb7a91dac8a0ccbab9b0955b5f97429cde8201b04bebb3eea35d97e5668e53`

## B · References

[1] dinastand. AFF_GPT: An Evidence-Oriented Protocol for Human-Governed AI Collaboration — Foundation Implementation, Failure Observations, and Design Refinement in Managed AI Environments. Zenodo, Technical Report R3, 9 December 2026. <https://doi.org/10.5281/zenodo.25013919>

[2] dinastand. MRT: Scientific Knowledge Transfer and Scope-Anchored Reintegration — Conceptual Foundations, Formal Architecture, Implementation and Preliminary Evaluation. Zenodo, MRT-TR-2026-01, v1.0, 2 December 2026. Japanese with English abstract. <https://doi.org/10.5281/zenodo.24750985>

[3] Y. Du, S. Li, A. Torralba, J. B. Tenenbaum and I. Mordatch. Improving Factuality and Reasoning in Language Models through Multiagent Debate. ICML, PMLR 235, 11733–11763, 2024. <https://proceedings.mlr.press/v235/du24e.html>

[4] H. Poblete, A. Cravero and N. Diaz. A Governed Human–AI–Agent Workflow for Specialized Data and Data Engineering Agents: Authorization, Verification, and Provenance. Electronics 15(21), 5135, 2026. <https://doi.org/10.3390/electronics15215135>

[5] S. Leo et al. Recording provenance of workflow runs with RO-Crate. PLOS ONE 19(9), e0309210, 2024. <https://doi.org/10.1371/journal.pone.0309210>

[6] M. Sampath, R. Sengupta, S. Lafortune, K. Sinnamohideen and D. Teneketzis. Diagnosability of Discrete-Event Systems. IEEE Transactions on Automatic Control 40(9), 1555–1575, 1995. <https://doi.org/10.1109/9.412626>

[7] J. Lu et al. ToolSandbox: A Stateful, Conversational, Interactive Evaluation Benchmark for LLM Tool Use Capabilities. Findings of the Association for Computational Linguistics: NAACL 2025. <https://doi.org/10.18653/v1/2025.findings-naacl.65>

[8] Z. Cao et al. Trial by Trace: Benchmarking AI Agent Harnesses for Reliability and Failure Attribution. Preprint, arXiv:2610.32285, 2026. <https://arxiv.org/abs/2610.32285>

[9] N. Kahani and M. Bagherzadeh. Mutation Testing for Multi-Agent Workflows. Preprint, arXiv:2611.09895, 2026. Comparison limited to the abstract. <https://arxiv.org/abs/2611.09895>

[10] S. Xu. Idempotency Is Not Recovery: A Fault-Injection Study of Language-Model Agent Tool Actions. Preprint, arXiv:2611.23353v2, 2026. Version 2 consulted. <https://arxiv.org/abs/2611.23353v2>

[11] T. Bray, ed. The JavaScript Object Notation (JSON) Data Interchange Format. RFC 8259, section 6, December 2017. <https://www.rfc-editor.org/rfc/rfc8259.html#section-6>
