---
ns: LAW
aliases: ["_GET_RECOGNITION_BY_WITNESS_OF_PED_OUTFIT"]
confidence: rage.tools exe-ghidra-consensus-3
---
## _GET_RECOGNITION_BY_LAW_OF_PED_WITH_OUTFIT

```c
// 0x10C356DB91BC37FE
int _GET_RECOGNITION_BY_LAW_OF_PED_WITH_OUTFIT(Ped p0, int outfitHandle, Hash lawFaction, BOOL incidentActive, Any unused, BOOL p5, BOOL p6);
```

## Parameters
* **p0**:
* **outfitHandle**:
* **lawFaction**:
* **incidentActive**:
* **unused**:
* **p5**:
* **p6**:

## Return value

## Research
```json
{
 "rva": "0x03E87490",
 "calls": 4,
 "arg_cells": 8,
 "return_cells": 1,
 "evidence": "ped law record (0 faction = default at +0xcc00) scores a record built from the id (16-bit) via 14236d3b0; returns 3 when score >= 0.5 else 1. Scripts pass _GET_HANDLE_OF_PERSCHAR_OUTFIT and IS_LAW_INCIDENT_ACTIVE, test == 3. Placed after 0x6D33. | third blind reading agrees: _GET_RECOGNITION_STATUS_OF_PED_BY_LAW"
}
```
