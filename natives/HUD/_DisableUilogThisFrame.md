---
ns: HUD
confidence: rage.tools estimate low
---
## _DISABLE_UILOG_THIS_FRAME

```c
// 0xAEB8E37D5C576D96
void _DISABLE_UILOG_THIS_FRAME();
```

## Research
```json
{
 "rva": "0x03E83BE0",
 "calls": 10,
 "arg_cells": 0,
 "return_cells": 0,
 "estimate": "HUD::_DISABLE_UILOG_THIS_FRAME",
 "estimate_confidence": "low",
 "estimate_evidence": "() ORs bit 0 into +0xa0 of UI manager 0x149dc5c30; a per-frame update clears it, and while set a pending-items reporter is blocked; scripts call it every frame in fight/intro scenes"
}
```
