---
ns: STATS
aliases: ["_STATS_ACTIVATE_GAME_MODE"]
confidence: rage.tools exe-ghidra-medium
---
## _STAT_MODE_ACTIVATE

```c
// 0xA0384CDFEE91C91E
void _STAT_MODE_ACTIVATE(Hash gameMode);
```

## Parameters
* **gameMode**:

## Research
```json
{
 "rva": "0x04464840",
 "calls": 14,
 "arg_cells": 1,
 "return_cells": 0,
 "evidence": "(hash) -> service 0x14a922f98 vfunc +0x30 sub-object vfunc +0x18; shares 0x145012860 with MISC::_TELEMETRY_SET_GAME_MODE; arcade scripts call 382F(story000) then A038(arcade hashes), and A038(story000) on leaving",
 "estimate": "STATS::_STATS_ACTIVATE_GAME_MODE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: 141ca3460: service 0x14a922f98 vfunc +0x30 -> sub-object vfunc +0x18 (hash); paired with 0x382F (+0x20 of the same sub-object): arcade minigames call 382F(0x5B5EEFFE story000) then A038(arcade hash), A038(0xE92206E3), and the reverse on exit; STAT word from called_with STAT_ID_*; activate < deactivate keeps the pair order"
}
```
