---
ns: ANIMSCRIPT
aliases: ["_GET_PED_BREATH_PHASE"]
confidence: rage.tools exe-ghidra-medium
---
## _ANIMSCRIPT_GET_PED_BREATH_PHASE

```c
// 0xFC796020E2D4594F
float _ANIMSCRIPT_GET_PED_BREATH_PHASE(Any* p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x031827A0",
 "calls": 1,
 "arg_cells": 1,
 "return_cells": 1,
 "evidence": "ped component slot 0xd -> 14529bba0 reads joaat(BreathPhase) from the anim data else time*rate/30, clamped 0..1; prefixed like _ANIMSCRIPT_IS_PED_* so the block sorts (Get<IsPed)"
}
```
