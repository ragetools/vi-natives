---
ns: LAW
aliases: ["_FORCE_LAW_ON_LOCAL_PLAYER_IMMEDIATELY"]
confidence: rage.tools exe-ghidra-medium
---
## _CREATE_INCIDENT_WITH_ENTITY

```c
// 0x3C94A39B6A9AEF07
int _CREATE_INCIDENT_WITH_ENTITY(Entity p0, int p1, Hash p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Return value

## Research
```json
{
 "rva": "0x03E83770",
 "calls": 2,
 "arg_cells": 4,
 "return_cells": 1,
 "evidence": "finds the entity's tracked record, looks the hash up in incident-type table +0x168, creates the incident (141c39210), stores arg 2 at +0x2c28 and returns incident id +0x2c2c or -1, as _CREATE_INCIDENT_WITH_PED does; FORCE_ would sort after CREATE_ITEMSET"
}
```
