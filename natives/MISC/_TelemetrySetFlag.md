---
ns: MISC
confidence: rage.tools estimate low
---
## _TELEMETRY_SET_FLAG

```c
// 0xD6AF14D882D375C4
void _TELEMETRY_SET_FLAG(unsigned int p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x044CADE0",
 "calls": 10,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "MISC::_TELEMETRY_SET_FLAG",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (hash, bool) -> FUN_1444d4780: a switch over a dozen hashes (0x0911D15F, 0x34E8D588, 0x3A1FE2CC, 0x70C2484F...) to a bit; FUN_14263a070 ORs it into DAT_1476cfb5c only when the bool is set (never cleared, no code reader); guess"
}
```
