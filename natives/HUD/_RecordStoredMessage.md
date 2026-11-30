---
ns: HUD
confidence: rage.tools estimate low
---
## _RECORD_STORED_MESSAGE

```c
// 0x14EE85DCABFB012E
void _RECORD_STORED_MESSAGE(Any p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x044C1ED0",
 "calls": 7,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "HUD::_RECORD_STORED_MESSAGE",
 "estimate_confidence": "low",
 "estimate_evidence": "FUN_141b91ca0(object,type) -> FUN_141b91d10 on the message history DAT_149e24dc8; gamemodes boxes {type 3/4, payload}, serializes it with _SERIALIZE_SCRIPT_OBJECT and passes it with its type"
}
```
