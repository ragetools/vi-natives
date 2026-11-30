---
ns: PLAYER
confidence: rage.tools estimate low
---
## _OVERRIDE_FOCUS_MODE

```c
// 0x0CF3C62C507E765A
void _OVERRIDE_FOCUS_MODE(BOOL p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x045041A0",
 "calls": 4,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "PLAYER::_OVERRIDE_FOCUS_MODE",
 "estimate_confidence": "low",
 "estimate_evidence": "Ref-counted push/pop of a global override (toggle ? mode : -1); on change calls vfunc +0x120 of the local player's active special ability (slot +0x70/+0x78) when its type +0x68 is 2; billionairepickup clears it with (0,0)."
}
```
