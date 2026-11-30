---
ns: HUD
aliases: ["_ACTIVATE_UI_STATE"]
confidence: rage.tools estimate low
---
## _ACTIVATE_HUD_CONTEXT

```c
// 0x21A883569B05C95E
void _ACTIVATE_HUD_CONTEXT(int p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x044BBD00",
 "calls": 16,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "HUD::_ACTIVATE_HUD_CONTEXT",
 "estimate_confidence": "low",
 "estimate_evidence": "queues command 0x5D615E8F with the hash on the HUD manager (shared with _SET_MISSION_HUD_SHOW_TIMER); twin of 0xB344 (0xD802307A); scripts call B344(a) then 21A8(b), and BAD6() then 21A8 when a screen is rebuilt; noun guessed"
}
```
