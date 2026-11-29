---
ns: PLAYER
confidence: rage.tools estimate low
---
## _ALTER_PLAYER_ACTION_SET_LABEL

```c
// 0x4A38EC146ADCB8B0
void _ALTER_PLAYER_ACTION_SET_LABEL(Any p0, Any p1, int p2, Any p3, Any p4, Any p5, Any* p6);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:
* **p3**:
* **p4**:
* **p5**:
* **p6**:

## Research
```json
{
 "rva": "0x044FC760",
 "calls": 5,
 "arg_cells": 7,
 "return_cells": 0,
 "estimate": "PLAYER::_ALTER_PLAYER_ACTION_SET_LABEL",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (target, localized text): FUN_1436d7d70 copies the text into +0x60 (FUN_1436d1cc0); scripts pass a formatted text with an int argument for action 0xF0A64772 on an entity; text role guessed"
}
```
