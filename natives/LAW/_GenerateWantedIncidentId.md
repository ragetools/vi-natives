---
ns: LAW
aliases: ["_GET_NEW_LAW_RECORD_ID"]
confidence: rage.tools exe-ghidra-consensus-3
---
## _GENERATE_WANTED_INCIDENT_ID

```c
// 0xCA2799013784FA60
int _GENERATE_WANTED_INCIDENT_ID(int seed);
```

## Parameters
* **seed**:

## Return value

## Research
```json
{
 "rva": "0x03C1AC00",
 "calls": 3,
 "arg_cells": 1,
 "return_cells": 1,
 "evidence": "Returns (seed<<32)|atomic counter++, an id generator. shared.cs passes a random 0..1000000 and uses the result as the id handed to the wanted-incident creation native (034A). | third blind reading agrees: _GENERATE_CRIME_INCIDENT_ID"
}
```
