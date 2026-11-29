---
ns: PLAYER
confidence: rage.tools estimate low
---
## _ALTER_PLAYER_ACTION_SET_HELP_TEXT

```c
// 0xA752236B2DB6B400
void _ALTER_PLAYER_ACTION_SET_HELP_TEXT(Any p0, Any p1, int p2, Any p3, Any p4, Any p5, Any* p6);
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
 "estimate_evidence": "confidence:low: (target, localized text): FUN_1436d7fc0 finds or creates the record and copies the text into +0x70 (FUN_1436d1d20 -> FUN_14047eb00); scripts pass _CREATE_LOCALIZED_TEXT(...) for action 0xF9DBF938 on a ped; which of the two text fields is the label is a guess"
}
```
