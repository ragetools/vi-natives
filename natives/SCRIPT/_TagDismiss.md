---
ns: SCRIPT
confidence: rage.tools estimate low
---
## _TAG_DISMISS

```c
// 0xC181F49F6446A4A6
void _TAG_DISMISS(unsigned int p0);
```

## Parameters
* **p0**:

## Research
```json
{
 "rva": "0x044662C0",
 "calls": 2778,
 "arg_cells": 1,
 "return_cells": 0,
 "estimate": "SCRIPT::_TAG_DISMISS",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: 145a69620 -> 141cfc8e0 -> 142999c70(mgr, id, 0,0,0,0): per record type (ped, PERSCHAR, train, volume, scenariopoint, combatgoal, pickup, weaponpickup) it releases the runtime objects and sets the tag state to 1, where shipped _TAG_RELEASE's core 14299a460 sets state 5; the verb must sort between _TAG_DEACTIVATE_SCOPE and _TAG_FLUSH_DEACTIVATED_SCOPES; which word (dismiss, delete, d"
}
```
