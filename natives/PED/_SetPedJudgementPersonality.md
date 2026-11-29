---
ns: PED
aliases: ["_SET_PED_INTERACTION_PERSONALITY"]
confidence: rage.tools estimate low
---
## _SET_PED_JUDGEMENT_PERSONALITY

```c
// 0xF8EFA055DB37D109
void _SET_PED_JUDGEMENT_PERSONALITY(Entity p0, unsigned int p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x04BD94E0",
 "calls": 19,
 "arg_cells": 3,
 "return_cells": 0,
 "estimate": "PED::_SET_PED_JUDGEMENT_PERSONALITY",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (ped,hash): event-response component FUN_144f013e0 +0x2e0 = hash, literals \"aggressive\",\"timid\",\"gang\",\"LAW\",\"wildanimal\",\"NONE\"; the behaviour matches RDR2 SET_PED_INTERACTION_PERSONALITY, but that sorts before the after-bound SET_PED_IS_IGNORED_BY_AUTO_OPEN_DOORS (3 calls), so either that anchor is wrong or the name differs"
}
```
