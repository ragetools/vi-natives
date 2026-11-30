---
ns: MISC
confidence: rage.tools estimate low
---
## _SET_INSTANCE_PARENT

```c
// 0xB720A727ED600671
void _SET_INSTANCE_PARENT(int p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04A8FF70",
 "calls": 1,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "MISC::_SET_INSTANCE_PARENT",
 "estimate_confidence": "low",
 "estimate_evidence": "(handle, handle) -> record(h1) +0x1c = record(h2) +4 in pool DAT_14a922ec8; gamemodes passes a handle obtained from a GUID lookup as the second; relation word guessed"
}
```
