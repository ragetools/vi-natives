---
ns: MISC
aliases: ["_0x76FFD428E41FDC9E"]
confidence: rage.tools estimate low
---
## _SET_INSTANCE_OPTION_FLAG

```c
// 0x76FFD428E41FDC9E
void _SET_INSTANCE_OPTION_FLAG(int handle, BOOL toggle);
```

## Parameters
* **handle**:
* **toggle**:

## Research
```json
{
 "rva": "0x04A8FF20",
 "calls": 0,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "MISC::_SET_INSTANCE_OPTION_FLAG",
 "estimate_confidence": "low",
 "estimate_evidence": "Validates handle (index>>8, generation byte) against pool 0x14a922ec8 and writes the bool to byte +0x53 of that entry; pool type unknown"
}
```
