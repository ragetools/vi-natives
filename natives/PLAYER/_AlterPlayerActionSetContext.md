---
ns: PLAYER
confidence: rage.tools estimate low
---
## _ALTER_PLAYER_ACTION_SET_CONTEXT

```c
// 0x68F80E1C8592CDC2
void _ALTER_PLAYER_ACTION_SET_CONTEXT(Any p0, Any p1, int p2, Any p3, Any p4, Any p5, Any p6, int p7);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:
* **p3**:
* **p4**:
* **p5**:
* **p6**:
* **p7**:

## Research
```json
{
 "rva": "0x044FC530",
 "calls": 1,
 "arg_cells": 8,
 "return_cells": 0,
 "estimate": "PLAYER::_ALTER_PLAYER_ACTION_SET_CONTEXT",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (target, struct{int,int,int}): FUN_1436d7bd0 finds or creates the record and writes three ints +0x54/+0x58/+0x5C (FUN_1436d1ca0); the script passes (0, 0, a place-like hash it next gives to 0x8292BC7DDD7DFB5C); meaning guessed"
}
```
