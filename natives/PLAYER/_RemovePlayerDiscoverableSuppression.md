---
ns: PLAYER
confidence: rage.tools exe-ghidra-medium
---
## _REMOVE_PLAYER_DISCOVERABLE_SUPPRESSION

```c
// 0xEEDC4C8A4BC07989
void _REMOVE_PLAYER_DISCOVERABLE_SUPPRESSION(int player, Any key, int value);
```

## Parameters
* **player**:
* **key**:
* **value**:

## Research
```json
{
 "rva": "0x045056D0",
 "calls": 2,
 "arg_cells": 3,
 "return_cells": 0,
 "evidence": "FUN_1445131f0 removes the (i64 key, int) entry from the array at discoverables manager +0xf8, the one 0xB18B4F1089F9F7DD adds to; same loop as 0x9852 on the other list.",
 "estimate": "PLAYER::_REMOVE_PLAYER_DISCOVERABLE_SUPPRESSION",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (player, i64 key, int) -> void: FUN_1445131f0 calls FUN_142847560 = FUN_142847570 on manager DAT_1478b0768 +0xf8, removing the entry 0xB18B adds; same loop as 0x9852 on the other branch of the script's mode test; list meaning guessed"
}
```
