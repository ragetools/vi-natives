---
ns: LAW
aliases: ["_SET_DISPATCH_ARRIVAL_DELAY_FOR_INCIDENT"]
confidence: rage.tools exe-ghidra-consensus
---
## _SET_CRIME_INCIDENT_DISPATCH_DELAY

```c
// 0x4095C5D4D9C37B64
void _SET_CRIME_INCIDENT_DISPATCH_DELAY(int incident, float seconds);
```

## Parameters
* **incident**:
* **seconds**:

## Research
```json
{
 "rva": "0x03E90330",
 "calls": 2,
 "arg_cells": 2,
 "return_cells": 0,
 "evidence": "143e96800 resolves the incident and stores the float at +0x3fb0 of its sub-object +0x2aa0; introprologue passes 30.0, then 15.0 after a 30 s timer, beside SET_DISPATCH_COPS_FOR_PLAYER; a delay is a guess | blind second reading: _SET_DISPATCH_ARRIVAL_DELAY_FOR_INCIDENT"
}
```
