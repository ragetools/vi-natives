---
ns: LAW
aliases: ["_GET_RESPONDING_LAW_VEHICLE_STATE"]
confidence: rage.tools exe-ghidra-medium
---
## _GET_RECOGNITION_STATE_FOR_PED_VEHICLE

```c
// 0x030E16E5AB6D70F9
int _GET_RECOGNITION_STATE_FOR_PED_VEHICLE(Ped p0, int lawFaction, BOOL incidentActive, BOOL p3, BOOL p4, BOOL p5);
```

## Parameters
* **p0**:
* **lawFaction**:
* **incidentActive**:
* **p3**:
* **p4**:
* **p5**:

## Return value

## Research
```json
{
 "rva": "0x03E87320",
 "calls": 24,
 "arg_cells": 7,
 "return_cells": 1,
 "evidence": "same shape as 0x1386 but first resolves a related entity of the ped (1402096b0) before the search 140086070; 1 or 3 by score >= 0.5; called with 0x1386/0xB436 for Hash(law). Vehicle noun is a guess.",
 "estimate": "LAW::_GET_RESPONDING_LAW_VEHICLE_STATE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: same shape as 0x1386 with 142dc4940 (calls 1402096b0/14037d510) as the search; vehicle comes from the model estimate only"
}
```
