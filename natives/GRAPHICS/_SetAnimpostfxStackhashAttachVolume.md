---
ns: GRAPHICS
aliases: ["_SET_ANIMPOSTFX_INT_PARAM"]
confidence: rage.tools estimate low
---
## _SET_ANIMPOSTFX_STACKHASH_ATTACH_VOLUME

```c
// 0xBA6669384FF81113
void _SET_ANIMPOSTFX_STACKHASH_ATTACH_VOLUME(int p0, int p1, int p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Research
```json
{
 "rva": "0x03C124B0",
 "calls": 1,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "GRAPHICS::_SET_ANIMPOSTFX_STACKHASH_ATTACH_VOLUME",
 "estimate_confidence": "low",
 "estimate_evidence": "(hash,int,int) queued on the anim-postfx command list (FUN_1428dfcd0 check, DAT_14ab76158 lock, 0x50-byte entries) like the other postfx setters; meditationminigame passes a playing stackhash with (2, id) right after 0x992F(2, id, ...). Meaning of the ints unread."
}
```
