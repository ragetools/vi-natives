---
ns: LAW
aliases: ["_GET_WANTED_INCIDENT_OUTER_RADIUS"]
confidence: rage.tools exe-ghidra-consensus
---
## _GET_WANTED_INCIDENT_RESPONSE_RADIUS

```c
// 0xCBFBC5628262AF10
float _GET_WANTED_INCIDENT_RESPONSE_RADIUS(int incidentType, BOOL useAltRadius, BOOL p2, BOOL p3);
```

## Parameters
* **incidentType**:
* **useAltRadius**:
* **p2**:
* **p3**:

## Return value

## Research
```json
{
 "rva": "0x03E882B0",
 "calls": 12,
 "arg_cells": 4,
 "return_cells": 1,
 "evidence": "Finds an incident-type record (callee shared with _GET_WANTED_INCIDENT_TYPE_SEARCH_RADIUS) and returns one float of +0x24..+0x48 picked by the three bools; scripts feed it incident info f_4C and 0x7889's flag and size blips/volumes by it. | blind second reading: _GET_WANTED_INCIDENT_RADIUS_FOR_TYPE"
}
```
