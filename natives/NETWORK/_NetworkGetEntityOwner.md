---
ns: NETWORK
aliases: ["_NETWORK_GET_PLAYER_OWNER_OF_NETWORK_ID"]
confidence: rage.tools exe-ghidra-consensus
---
## _NETWORK_GET_ENTITY_OWNER

```c
// 0xBC36A7C1593F878B
int _NETWORK_GET_ENTITY_OWNER(Entity p0);
```

## Parameters
* **p0**:

## Return value

## Research
```json
{
 "rva": "0x04C14AC0",
 "calls": 27,
 "arg_cells": 2,
 "return_cells": 1,
 "evidence": "Stub: entity argument ignored, returns 0xFF (invalid player index); scripts compare an event's player byte with it on PLAYER_PED_ID; between NETWORK_GET_ENTITY_IS_NETWORKED and NETWORK_GET_LOCAL_HANDLE. | blind second reading: _NETWORK_GET_ENTITY_OWNER_PLAYER_INDEX"
}
```
