---
ns: MISC
confidence: rage.tools estimate low
---
## _CLAIM_COMPOUND

```c
// 0x1790CCB4DF2EC0CF
void _CLAIM_COMPOUND(int p0, int p1, int p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Research
```json
{
 "rva": "0x03C05280",
 "calls": 3,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "MISC::_CLAIM_COMPOUND",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (compound hash, claimant, flags): 142afae30 stores claimant +0x28 and flags +0x2c on the compound record (142af9690) and posts event 2; shared ORs/clears flag bits and reads them back with 0xF775795FF626DC2A; sorts after _ADD_VEG_MODIFIER_ZONE; verb is a guess"
}
```
