---
ns: PLAYER
confidence: rage.tools estimate low
---
## _REMOVE_PLAYER_DISCOVERABLE_SUPPRESSION

```c
// 0xEEDC4C8A4BC07989
void _REMOVE_PLAYER_DISCOVERABLE_SUPPRESSION(int p0, Any p1, int p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Research
```json
{
 "rva": "0x045056D0",
 "calls": 2,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "PLAYER::_REMOVE_PLAYER_DISCOVERABLE_SUPPRESSION",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (player, i64 key, int) -> void: FUN_1445131f0 calls FUN_142847560 = FUN_142847570 on manager DAT_1478b0768 +0xf8, removing the entry 0xB18B adds; same loop as 0x9852 on the other branch of the script's mode test; list meaning guessed"
}
```
