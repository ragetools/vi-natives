---
ns: GRAPHICS
aliases: ["_ANIMPOSTFX_SET_POTENCY", "_SET_ANIMPOSTFX_STACK_POTENCY"]
confidence: rage.tools estimate low
---
## _SET_ANIMPOSTFX_STACKHASH_SLOT_POTENCY

```c
// 0xE923AD9F068D0F54
void _SET_ANIMPOSTFX_STACKHASH_SLOT_POTENCY(int p0, int p1, float p2);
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
 "estimate": "GRAPHICS::_SET_ANIMPOSTFX_STACKHASH_SLOT_POTENCY",
 "estimate_confidence": "low",
 "estimate_evidence": "(hash, index, float) -> FUN_142910f30 queued on the anim-postfx list; gamemodes sets indices 0,1,2 of one hash from an array. modpapi _ANIMPOSTFX_SET_POTENCY does not sort in the window."
}
```
