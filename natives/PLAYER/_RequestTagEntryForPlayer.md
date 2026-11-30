---
ns: PLAYER
aliases: ["_REQUEST_SCENARIO_TYPE_GLOBALLY"]
confidence: rage.tools estimate low
---
## _REQUEST_TAG_ENTRY_FOR_PLAYER

```c
// 0x27E79D1ED3E8D4CB
void _REQUEST_TAG_ENTRY_FOR_PLAYER(int p0, int p1, Hash p2, BOOL p3, BOOL p4);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:
* **p3**:
* **p4**:

## Research
```json
{
 "rva": "0x044611D0",
 "calls": 1,
 "arg_cells": 5,
 "return_cells": 0,
 "estimate": "PLAYER::_REQUEST_TAG_ENTRY_FOR_PLAYER",
 "estimate_confidence": "low",
 "estimate_evidence": "Adds a (hash, p1, p2, bool, bool) entry to the scenario request manager 140a54d90 (the one _REQUEST_SCENARIO_TYPE_FOR_PED uses) unless present, then streams it; script passes (0xA4BFC17A, p1, 0x7FFFFFFF, 0, 0)"
}
```
