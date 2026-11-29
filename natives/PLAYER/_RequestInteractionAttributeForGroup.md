---
ns: PLAYER
confidence: rage.tools estimate low
---
## _REQUEST_INTERACTION_ATTRIBUTE_FOR_GROUP

```c
// 0x19029EC4DFC9512D
void _REQUEST_INTERACTION_ATTRIBUTE_FOR_GROUP(int p0, unsigned int p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04505720",
 "calls": 15,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "PLAYER::_REQUEST_INTERACTION_ATTRIBUTE_FOR_GROUP",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (interaction group, hash): FUN_1445131b0 resolves class 0x6FB75677 and FUN_1436d8e90 validates the hash in sorted table DAT_148efdb40 and queues {group, hash, 1} on library queue +0x7740; literal 0xBB5474DF x6 unresolved; group-level twin of 0xF0A7 (table DAT_148efdb28, queue +0x72A0); word guessed; ATTRIBUTE < DATA < GROUP_REMOVE < GROUP_SETTING < PRIORITY keeps order"
}
```
