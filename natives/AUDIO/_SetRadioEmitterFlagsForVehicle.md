---
ns: AUDIO
confidence: rage.tools exe-ghidra-consensus
---
## _SET_RADIO_EMITTER_FLAGS_FOR_VEHICLE

```c
// 0x3EFE26EE3DC28856
void _SET_RADIO_EMITTER_FLAGS_FOR_VEHICLE(Vehicle p0, int flagMask, BOOL toggle);
```

## Parameters
* **p0**:
* **flagMask**:
* **toggle**:

## Research
```json
{
 "rva": "0x04BF9280",
 "calls": 3,
 "arg_cells": 4,
 "return_cells": 0,
 "evidence": "only vehicles with model flags +0x40a bit4/+0x41a bit6: mask bits 1/2/4/8 set bits 0/1/2/5 of +0x10 on a vehicle sub-object and mark it dirty (+0x298|=2); scripts toggle mask 8 on a boat; subsystem guessed | blind second reading: _SET_RADIO_EMITTER_VEHICLE_FLAGS"
}
```
