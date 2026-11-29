---
ns: SCRIPT
confidence: rage.tools estimate low
---
## _SET_ROBBERY_OVERRIDES

```c
// 0xA7FDE5C56C8ECF4A
void _SET_ROBBERY_OVERRIDES(int p0, Any* p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x0446A310",
 "calls": 1,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "SCRIPT::_SET_ROBBERY_OVERRIDES",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (site hash, struct {float +8, float +0xc}); 14446b3b0 finds the site in DAT_14ab76980, 142dfeba0 allocates the site override block +0x228 (0x28 bytes) and stores the two non-zero floats at +0/+4; script passes {0, 0.1} then 0x7D3B78487CB9A23B(site, 0); sorts before _SET_ROBBERY_SAFE_STATE"
}
```
