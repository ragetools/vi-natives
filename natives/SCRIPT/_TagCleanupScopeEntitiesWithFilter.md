---
ns: SCRIPT
confidence: rage.tools estimate low
---
## _TAG_CLEANUP_SCOPE_ENTITIES_WITH_FILTER

```c
// 0x8AA8F2901B2AADEC
void _TAG_CLEANUP_SCOPE_ENTITIES_WITH_FILTER(unsigned int p0, int p1, Any p2, Any p3, Any p4, Any p5);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:
* **p3**:
* **p4**:
* **p5**:

## Research
```json
{
 "rva": "0x04465E30",
 "calls": 329,
 "arg_cells": 6,
 "return_cells": 0,
 "estimate": "SCRIPT::_TAG_CLEANUP_SCOPE_ENTITIES_WITH_FILTER",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: 144479030 -> 141c333b0 sets flags[6] = 1 then 142a19690 with the same std::function filter as 0xF656 (renamed WITH_FILTER to match it); mode 1 runs 142a00f00 over the scope's lists, which acts only on an active scope and sets tag state 2 then queues a job; the flag bytes are per-type on/off states, so CLEANUP holds only for the zero flags scripts mostly pass"
}
```
