---
ns: LAW
aliases: ["_SET_PED_WANTED_SUPPRESSED_BY_SCRIPT"]
confidence: rage.tools exe-ghidra-medium
---
## _SET_WANTED_ACTION_INHIBITED_BY_SCRIPT

```c
// 0xB6D3463D3684A7C8
void _SET_WANTED_ACTION_INHIBITED_BY_SCRIPT(Ped p0, BOOL toggle);
```

## Parameters
* **p0**:
* **toggle**:

## Research
```json
{
 "rva": "0x03E918E0",
 "calls": 1130,
 "arg_cells": 3,
 "return_cells": 0,
 "evidence": "true adds the calling script thread id to the ped's law list +0x5f44 (cap +0x5f3c) and fires an event; false removes it. 1130 calls, often beside CLEAR_PLAYER_WANTED_LEVEL / _ABSOLVE_PED_CRIMES to suppress wanted for a ped.",
 "estimate": "LAW::_SET_PED_WANTED_SUPPRESSED_BY_SCRIPT",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (ped, bool): true adds the calling script thread id to the ped component list +0x5f44 (cap +0x5f3c) and fires an event on the first add, false removes it; bracket unordered, no sibling named; unchanged"
}
```
