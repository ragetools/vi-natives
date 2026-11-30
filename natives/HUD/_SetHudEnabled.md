---
ns: HUD
aliases: ["_SET_BLOCK_PLAYER_INTERACTION_EVENTS"]
confidence: rage.tools estimate low
---
## _SET_HUD_ENABLED

```c
// 0xE51744387071BD00
void _SET_HUD_ENABLED(BOOL p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x045062B0",
 "calls": 28,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "HUD::_SET_HUD_ENABLED",
 "estimate_confidence": "low",
 "estimate_evidence": "(bool): writes global 0x149E24F68 next to the interactive-focus pools; scripts set 1 during scripted sequences and 0 in cleanup, always paired opposite to 0xA9E4"
}
```
