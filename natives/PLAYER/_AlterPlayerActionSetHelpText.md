---
ns: PLAYER
confidence: rage.tools estimate low
---
## _ALTER_PLAYER_ACTION_SET_HELP_TEXT

```c
// 0xA752236B2DB6B400
void _ALTER_PLAYER_ACTION_SET_HELP_TEXT(Vector3* p0, Any p1, Any* p2, Any p3, Any p4, Any p5, Any p6);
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
 "rva": "0x044FC690",
 "calls": 3,
 "arg_cells": 7,
 "return_cells": 0,
 "estimate": "PLAYER::_ALTER_PLAYER_ACTION_SET_HELP_TEXT",
 "estimate_confidence": "low",
 "estimate_evidence": "(target, localized text): text resolved via the shared text reader and copied into the override record's +0x70 string (FUN_1436d7fc0 / hash-only FUN_1436d86d0); scripts pass _CREATE_LOCALIZED_TEXT for an entity action; which UI text +0x70 is, is guessed"
}
```
