---
ns: LAW
confidence: rage.tools exe-behaviour-medium
---
## _CREATE_INCIDENT_WITH_PED

```c
// 0x4E6568CC610F8304
int _CREATE_INCIDENT_WITH_PED(Entity p0, int p1, int p2);
```

## Parameters
* **p0**:
* **p1**:
* **p2**:

## Return value

## Research
```json
{
 "rva": "0x03E83800",
 "calls": 12,
 "arg_cells": 4,
 "return_cells": 1,
 "evidence": "ped + int a + hash b -> int: a resolved by 1408bc520 and stored at incident +0x2c28, b looked up in incident-type table DAT_149e40a68+0x168, 142f48f90(ped,0,type) creates the incident (gated by crime-suppression mask 0x54 of DAT_14a1e8940), returns incident id +0x2c2c or -1; scripts call it on knocked-out or tagged peds; neighbour 0x3C94 (entity variant via 14502f2b0/141c39210) sorts before it, so"
}
```
