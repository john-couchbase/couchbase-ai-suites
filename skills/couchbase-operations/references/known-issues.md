# Known issues and bounded repairs

| Observation | Check and response | Evidence boundary |
|---|---|---|
| AI Functions Healthy but inference fails | Run one bounded real SQL function before seeding; inspect nested Query/service errors. Recheck scope/region/model binding. If still failing, create a separately authorized fresh binding and probe it. Never overwrite another owner's binding. | A fresh binding worked in the recent run; the old binding's exact cause was not proven. |
| Small model invents labels | Provide the allowed label set, validate output, count unknown labels separately, compare same unique rows. | Proposed improvement, not measured success yet. |
| Summary misses content | Compare actual input/chunks with model limits and expected facts. Check prompt and reader as alternatives to truncation. | Low coverage alone does not prove truncation. |
| Temperature zero varies | Repeat a fixed subset and report ranges. | Do not claim deterministic model outputs. |
| Judge reply is unusable | Save raw reply and usage before parsing, record invalid/truncated/ungraded. | Missing raw replies cannot be reconstructed as known failures. |
| Retrieval misses codes or paraphrases | Compare keyword and vectors on separate slices, then merged ranks. | Candidate choice until measured on the target corpus. |
| BQ rankings change | Compare full vectors and rescored candidates; final-test shortlist begins at 40. | 32x raw-bit reduction is not 32x total index savings. |
| Billing export denied | Confirm required read-only access; retain estimates and allowances with timestamps. | No invoice claim from token estimates. |
| Long resource creation | Read current provisioning state; bounded waits and updates. | Waiting is not a reason to duplicate resources. |
| Temporary cluster no longer needed | Export authorized evidence, delete owned run resources, verify absence. | Paused storage may still bill; do not equate pause with deletion. |
