---
ns: LAW
aliases: ["_GET_RESPONDING_LAW_GROUP_STATE"]
confidence: rage.tools exe-ghidra-medium
---
## _GET_RECOGNITION_STATE_FOR_PED_APPEARANCE

```c
// 0x13862361F7FDA81F
int _GET_RECOGNITION_STATE_FOR_PED_APPEARANCE(Ped p0, int lawFaction, BOOL incidentActive, BOOL p3, BOOL p4, BOOL p5);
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
 "rva": "0x03E871C0",
 "calls": 38,
 "arg_cells": 7,
 "return_cells": 1,
 "evidence": "ped law component (default faction +0xcc00 when 0) -> search 142dc4350 for the ped's entity with game time; returns 3 when the found score >= 0.5 else 1; scripts pass IS_LAW_INCIDENT_ACTIVE and test 3/2 (recognised).",
 "estimate": "LAW::_GET_RESPONDING_LAW_GROUP_STATE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: (ped, faction or jurisdiction hash, incidentActive, unused, bool, bool) -> 1 or 3: ped law component 144f68b80 (default jurisdiction +0xcc00), 142dc4350 search with game time, 3 when the found score >= threshold; callers test != 1; sibling of 0xB436/0x030E (1410aa230, 142dc4940); the model estimate's counts do not match the 1/3 return"
}
```
