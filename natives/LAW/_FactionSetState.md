---
ns: LAW
confidence: rage.tools estimate low
---
## _FACTION_SET_STATE

```c
// 0xA1CFFEF1A3F42846
void _FACTION_SET_STATE(int p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04468D20",
 "calls": 1,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "LAW::_FACTION_SET_STATE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (faction hash, int); thunk 143335a60 -> 143335a90 on table 0x148568a78; the script passes a hash checked with _IS_FACTION_OF_TYPE(h, 2) first; one call; sorts after DOES_SCRIPT_WITH_NAME_HASH_EXIST"
}
```
