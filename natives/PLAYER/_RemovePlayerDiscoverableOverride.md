---
ns: PLAYER
confidence: rage.tools estimate low
---
## _REMOVE_PLAYER_DISCOVERABLE_OVERRIDE

```c
// 0x985271180EE35A67
void _REMOVE_PLAYER_DISCOVERABLE_OVERRIDE(int p0, Any p1, int p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Research
```json
{
 "rva": "0x04505680",
 "calls": 2,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "PLAYER::_REMOVE_PLAYER_DISCOVERABLE_OVERRIDE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (player, i64 key, int) -> void: FUN_144513230 calls FUN_142847610 = FUN_142847570 on discoverables manager DAT_1478b0768 +0x108, removing the (key, int) entry from that 16-byte array; 0xF7C6 adds to the same list; the pairs come from 0xB330; list meaning guessed; OVERRIDE < SUPPRESSION keeps 0x9852 < 0xEEDC"
}
```
