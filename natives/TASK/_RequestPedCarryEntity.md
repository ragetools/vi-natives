---
ns: TASK
confidence: rage.tools estimate low
---
## _REQUEST_PED_CARRY_ENTITY

```c
// 0x7732FA1794976637
void _REQUEST_PED_CARRY_ENTITY(Entity p0, Entity p1, unsigned int p2, int p3, BOOL p4);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:
* **p3**:
* **p4**:

## Research
```json
{
 "rva": "0x044C2340",
 "calls": 60,
 "arg_cells": 7,
 "return_cells": 0,
 "estimate": "TASK::_REQUEST_PED_CARRY_ENTITY",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (ped, entity, slotHash, int, bool); handler helper halts in Ghidra; slot hashes are carry attach points (0xC9843C43 human_left_hand, 0x831E3BE5 human_duffle_back, 0xAC227AF4); scripts follow it with 0x33CEBBB25F6FBF3B(entity, human_duffle_back); sorts _REQUEST_CARRIABLE_CONFIG < it < REQUEST_STREAMED_TXD"
}
```
