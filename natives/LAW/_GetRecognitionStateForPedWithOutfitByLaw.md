---
ns: LAW
aliases: ["_GET_RECOGNITION_BY_LAW_OF_PED_OUTFIT"]
confidence: rage.tools exe-ghidra-medium
---
## _GET_RECOGNITION_STATE_FOR_PED_WITH_OUTFIT_BY_LAW

```c
// 0x6D33F1CC8C1FB6A6
int _GET_RECOGNITION_STATE_FOR_PED_WITH_OUTFIT_BY_LAW(Ped p0, int outfitCollection, int lawFaction, BOOL incidentActive, Any p4, BOOL p5, BOOL p6);
```

## Parameters
* **p0**:
* **outfitCollection**:
* **lawFaction**:
* **incidentActive**:
* **p4**:
* **p5**:
* **p6**:

## Return value

## Research
```json
{
 "rva": "0x03E873D0",
 "calls": 6,
 "arg_cells": 8,
 "return_cells": 1,
 "evidence": "builds a query from an outfit collection (1430212c0) and scores it in the ped's law component (14236d300 -> 142dc4590): 3 when >= 0.5 else 1; gamemodes compares the state before/after _REMOVE_OUTFIT_COLLECTION_ITEM.",
 "estimate": "LAW::_GET_RECOGNITION_BY_LAW_OF_PED_OUTFIT",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: 8 cells (ped, int, outfit collection, int, IS_LAW_INCIDENT_ACTIVE, ...) -> enum via 143eb0210/14236d300; script releases the collection with _RELEASE_OUTFIT_COLLECTION and treats 3 as a special value; pair of 10C3"
}
```
