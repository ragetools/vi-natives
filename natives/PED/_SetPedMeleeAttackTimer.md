---
ns: PED
confidence: rage.tools exe-ghidra-consensus
---
## _SET_PED_MELEE_ATTACK_TIMER

```c
// 0xD97D0242193AB931
void _SET_PED_MELEE_ATTACK_TIMER(Ped p0, float timeRange, Hash attackType);
```

## Parameters
* **p0**:
* **timeRange**:
* **attackType**:

## Research
```json
{
 "rva": "0x04BD9CA0",
 "calls": 28,
 "arg_cells": 4,
 "return_cells": 0,
 "evidence": "Gets/creates melee component (shared with _SET_PED_BRAWLING_STYLE), stores a 2-float cell under the hash (FUN_140d5d4b0), dirty bit 3. Scripts pass a min/max pair 2000/4000 or 4000/6000 ms with hash 0xDD676155 on melee enemies. | blind second reading: _SET_PED_MELEE_ATTACK_DELAY"
}
```
