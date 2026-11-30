---
ns: MISC
confidence: rage.tools estimate low
---
## _SET_INSTANCE_STATE

```c
// 0xDC187D6CAD049810
void _SET_INSTANCE_STATE(int p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04A8FFC0",
 "calls": 8,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "MISC::_SET_INSTANCE_STATE",
 "estimate_confidence": "low",
 "estimate_evidence": "(handle, state) -> 14173cd90 validates the pool DAT_14a922ec8 handle and changes record +0 state: 0->1 starts loading (1418a2d80), 2 queues removal; gamemodes passes 1 and 2 around item loops and callbacks"
}
```
