---
ns: GRAPHICS
aliases: ["_ANIMPOSTFX_SET_POTENCY"]
confidence: rage.tools estimate low
---
## _SET_ANIMPOSTFX_STACK_POTENCY

```c
// 0xE923AD9F068D0F54
void _SET_ANIMPOSTFX_STACK_POTENCY(int p0, int p1, float p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Research
```json
{
 "rva": "0x03C12660",
 "calls": 5,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "GRAPHICS::_SET_ANIMPOSTFX_STACK_POTENCY",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (postfx hash, index 0..2, float) -> FUN_142910f30 (postfx stack, DAT_14ab76158 lock); gamemodes sets indices 0,1,2 on one hash (old listing estimate _ANIMPOSTFX_SET_POTENCY, which cannot sort here); noun of the indexed value unknown"
}
```
