---
ns: PED
aliases: ["_SET_AI_DECISION_FLAGS"]
confidence: rage.tools exe-ghidra-consensus-3
---
## _SET_AI_BLOCKING_FLAGS

```c
// 0x0CFD5B7FA2B4C3AC
void _SET_AI_BLOCKING_FLAGS(Ped p0, int flags);
```

## Parameters
* **p0**:
* **flags**:

## Research
```json
{
 "rva": "0x03C121F0",
 "calls": 3,
 "arg_cells": 3,
 "return_cells": 0,
 "evidence": "(ped, flags): bit 0 -> 1413ce0e0 (shared with SET_BLOCKING_OF_NON_TEMPORARY_EVENTS), bit 1 -> bit 2 of +0xe4b of ped comp 144fa1860, bit 2 picks the immediate vs normal scenario exit (1411ca580/520). Scripts pass 1 or 2. | third blind reading agrees: _SET_AI_EVENT_BLOCKING_FLAGS"
}
```
