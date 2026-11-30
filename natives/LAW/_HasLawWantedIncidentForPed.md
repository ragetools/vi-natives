---
ns: LAW
confidence: rage.tools exe-ghidra-consensus
---
## _HAS_LAW_WANTED_INCIDENT_FOR_PED

```c
// 0xF0A0B942B6F71A39
BOOL _HAS_LAW_WANTED_INCIDENT_FOR_PED(Ped p0, Hash faction);
```

## Parameters
* **p0**:
* **faction**:

## Return value

## Research
```json
{
 "rva": "0x03E88F40",
 "calls": 17,
 "arg_cells": 3,
 "return_cells": 1,
 "evidence": "Finds the ped's incident slot for the faction (callee shared with IS_LAW_INCIDENT_ACTIVE), resolves the incident and returns its vfunc +0x88; shared.cs requires it after _DOES_FACTION_EXIST before _GET_WANTED_INCIDENT_FOR_PED. | blind second reading: _HAS_PED_WANTED_INCIDENT_FOR_FACTION"
}
```
