---
ns: LAW
aliases: ["_GET_RESPONDING_LAW_PED_STATE"]
confidence: rage.tools exe-ghidra-medium
---
## _GET_RECOGNITION_STATE_FOR_PED_IDENTITY

```c
// 0xB436A07F7A99227E
int _GET_RECOGNITION_STATE_FOR_PED_IDENTITY(Ped p0, int lawFaction, BOOL incidentActive, BOOL p3, BOOL p4, BOOL p5);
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
 "rva": "0x03E87270",
 "calls": 37,
 "arg_cells": 7,
 "return_cells": 1,
 "evidence": "same shape as 0x1386 with search 1410aa230/142dc45a0; 1 or 3 by score >= 0.5; story ORs it with 0x1386 and 0x030E (!= 1) for Hash(law). Which recognition channel it is is a guess.",
 "estimate": "LAW::_GET_RESPONDING_LAW_PED_STATE",
 "estimate_confidence": "low",
 "estimate_evidence": "confidence:low: same shape as 0x1386 with 1410aa230 as the search; called together with it and 0x030E (all compared != 1)"
}
```
