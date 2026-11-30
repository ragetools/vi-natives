---
ns: MISC
confidence: rage.tools estimate low
---
## _SET_ACTIVITY_TYPE_ENABLED

```c
// 0xE92A63AAFC1B8176
void _SET_ACTIVITY_TYPE_ENABLED(int p0, BOOL p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04A8DD10",
 "calls": 4,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "MISC::_SET_ACTIVITY_TYPE_ENABLED",
 "estimate_confidence": "low",
 "estimate_evidence": "(byte kind, bool) -> 141e44fb0 sets/clears bit kind of bitset 147bd6178 and on change updates the byte-keyed map 14a922da8; story000 sets (4,1) on start and (4,0) on end"
}
```
