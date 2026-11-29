---
ns: AUDIO
confidence: rage.tools estimate low
---
## _INTERRUPT_SCRIPTED_CONVERSATION

```c
// 0xA3A3D0595FE75ED1
void _INTERRUPT_SCRIPTED_CONVERSATION(int p0, Entity p1, int p2, int p3, int p4, BOOL p5, BOOL p6, BOOL p7);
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
 "rva": "0x04BF5140",
 "calls": 2,
 "arg_cells": 9,
 "return_cells": 0,
 "estimate": "AUDIO::_INTERRUPT_SCRIPTED_CONVERSATION",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (conv id, ped, hash, hash, int, bool x3): finds the conversation (FUN_142aa6c00), builds an entry (FUN_142aa82d0) with the ped and two hashes and adds it (FUN_140add3d0); GTA V INTERRUPT_CONVERSATION sorts here but takes 3 args; that it interrupts rather than adds is a guess"
}
```
