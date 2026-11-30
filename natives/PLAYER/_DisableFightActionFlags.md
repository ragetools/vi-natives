---
ns: PLAYER
aliases: ["_DISABLE_GAMEPLAY_FEATURES"]
confidence: rage.tools estimate low
---
## _DISABLE_FIGHT_ACTION_FLAGS

```c
// 0xEF835089D65467A5
void _DISABLE_FIGHT_ACTION_FLAGS(int p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x04BC9550",
 "calls": 12,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "PLAYER::_DISABLE_FIGHT_ACTION_FLAGS",
 "estimate_confidence": "low",
 "estimate_evidence": "local player (DAT_14ab56e38) component shared with _SET_PED_TARGET_ACTION_DISABLE_FLAGS, dirty bits 9/10, clears mask bits at +0x10868 obj +0xc; twin of 0x20C9 which ORs them; scripts pass 32/182 around missions"
}
```
