---
ns: LAW
confidence: rage.tools estimate low
---
## _GET_ENTITIES_INVOLVED_IN_INCIDENT

```c
// 0x6EB039853E3CE8B9
void _GET_ENTITIES_INVOLVED_IN_INCIDENT(int p0, int p1);
```

## Parameters
* **p0**:
* **p1**:

## Research
```json
{
 "rva": "0x03E853D0",
 "calls": 1,
 "arg_cells": 2,
 "return_cells": 0,
 "estimate": "LAW::_GET_ENTITIES_INVOLVED_IN_INCIDENT",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: 143eb27b0(incident id via 141397390, itemset via 1408bc530) adds the incident's entities to the itemset; sorts between _GET_ELEMENTS_OF_OUTFIT and _GET_ENTITY_FROM_ITEM"
}
```
