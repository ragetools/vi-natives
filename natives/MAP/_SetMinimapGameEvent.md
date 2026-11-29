---
ns: MAP
confidence: rage.tools estimate low
---
## _SET_MINIMAP_GAME_EVENT

```c
// 0x5A802FD298FC7A2C
void _SET_MINIMAP_GAME_EVENT(int p0, int p1, int p2, int p3);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:
* **p3**:

## Research
```json
{
 "rva": "0x044C2770",
 "calls": 4,
 "arg_cells": 4,
 "return_cells": 0,
 "estimate": "MAP::_SET_MINIMAP_GAME_EVENT",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (hash, int, int, int) -> FUN_1444ef360: builds an event object (FUN_142630ff0, vtable 0x146203a50, fields +0x40..+0x50 with the player id from FUN_1429e1110), queues it (FUN_140bb9650) and calls FUN_14262de50(2); scripts pass 0xB88DBB3F \"crash\" when 0x455AEFAC(0x66ADA297) is false; noun and prefix are guesses (bracket not ordered)"
}
```
